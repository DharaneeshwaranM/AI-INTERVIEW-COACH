import os
import random
import uuid
from datetime import datetime

from flask import (
    Blueprint, render_template, request, redirect, url_for, session, flash,
    send_file, jsonify, abort
)
from werkzeug.utils import secure_filename

from config import Config
from database import get_connection
from utils.decorators import login_required
from utils.ai_engine import evaluate_answer
from utils.pdf_generator import generate_interview_report
from utils.resume_parser import extract_text_from_resume, suggest_role_from_resume

interview_bp = Blueprint("interview", __name__)


@interview_bp.route("/interview/setup")
@login_required
def setup():
    suggested_role = request.args.get("suggested_role")
    return render_template(
        "interview_setup.html",
        roles=Config.JOB_ROLES,
        difficulties=Config.DIFFICULTIES,
        companies=Config.COMPANIES,
        suggested_role=suggested_role,
    )


@interview_bp.route("/interview/start", methods=["POST"])
@login_required
def start():
    role = request.form.get("role")
    difficulty = request.form.get("difficulty")
    company = request.form.get("company") or "General"

    if role not in Config.JOB_ROLES:
        flash("Please select a valid job role.", "error")
        return redirect(url_for("interview.setup"))

    conn = get_connection()

    if difficulty == "Mixed" or difficulty not in Config.DIFFICULTIES:
        questions = conn.execute(
            "SELECT * FROM questions WHERE role = ?", (role,)
        ).fetchall()
        difficulty_label = "Mixed"
    else:
        questions = conn.execute(
            "SELECT * FROM questions WHERE role = ? AND difficulty = ?", (role, difficulty)
        ).fetchall()
        difficulty_label = difficulty

    if len(questions) < 5:
        conn.close()
        flash("Not enough questions available for this selection. Try another combination.", "error")
        return redirect(url_for("interview.setup"))

    sample_size = min(Config.QUESTIONS_PER_INTERVIEW, len(questions))
    selected = random.sample(questions, sample_size)

    cur = conn.execute(
        "INSERT INTO interviews (user_id, role, difficulty, company, status) VALUES (?, ?, ?, ?, 'in_progress')",
        (session["user_id"], role, difficulty_label, company)
    )
    interview_id = cur.lastrowid

    for q in selected:
        conn.execute(
            "INSERT INTO interview_answers (interview_id, question_id) VALUES (?, ?)",
            (interview_id, q["id"])
        )
    conn.commit()
    conn.close()

    return redirect(url_for("interview.question", interview_id=interview_id, q_num=1))


def _get_interview_or_404(conn, interview_id):
    interview = conn.execute(
        "SELECT * FROM interviews WHERE id = ? AND user_id = ?", (interview_id, session["user_id"])
    ).fetchone()
    if not interview:
        abort(404)
    return interview


@interview_bp.route("/interview/<int:interview_id>/question/<int:q_num>", methods=["GET", "POST"])
@login_required
def question(interview_id, q_num):
    conn = get_connection()
    interview = _get_interview_or_404(conn, interview_id)

    answers = conn.execute(
        "SELECT ia.*, q.question AS q_text, q.ideal_answer, q.keywords, q.difficulty AS q_difficulty "
        "FROM interview_answers ia JOIN questions q ON ia.question_id = q.id "
        "WHERE ia.interview_id = ? ORDER BY ia.id",
        (interview_id,)
    ).fetchall()

    total_questions = len(answers)
    if q_num < 1 or q_num > total_questions:
        conn.close()
        abort(404)

    current = answers[q_num - 1]

    if request.method == "POST":
        user_answer = request.form.get("answer", "").strip()
        time_taken = int(request.form.get("time_taken", 0) or 0)

        result = evaluate_answer(user_answer, current["ideal_answer"], current["keywords"])

        conn.execute("""
            UPDATE interview_answers SET
                user_answer = ?, grammar_score = ?, keyword_score = ?, similarity_score = ?,
                completeness_score = ?, overall_score = ?, grammar_issues = ?, missing_keywords = ?,
                matched_keywords = ?, suggestions = ?, strengths = ?, weaknesses = ?, time_taken = ?,
                answered_at = ?
            WHERE id = ?
        """, (
            user_answer, result["grammar_score"], result["keyword_score"], result["similarity_score"],
            result["completeness_score"], result["overall_score"],
            " | ".join(result["grammar_issues"]), ", ".join(result["missing_keywords"]),
            ", ".join(result["matched_keywords"]), " | ".join(result["suggestions"]),
            " | ".join(result["strengths"]), " | ".join(result["weaknesses"]), time_taken,
            datetime.now().isoformat(), current["id"]
        ))
        conn.commit()
        conn.close()

        if q_num < total_questions:
            return redirect(url_for("interview.question", interview_id=interview_id, q_num=q_num + 1))
        return redirect(url_for("interview.complete", interview_id=interview_id))

    conn.close()
    return render_template(
        "interview.html",
        interview=interview,
        current=current,
        q_num=q_num,
        total_questions=total_questions,
        seconds_per_question=Config.SECONDS_PER_QUESTION,
    )


@interview_bp.route("/interview/<int:interview_id>/complete")
@login_required
def complete(interview_id):
    conn = get_connection()
    interview = _get_interview_or_404(conn, interview_id)

    answers = conn.execute(
        "SELECT * FROM interview_answers WHERE interview_id = ?", (interview_id,)
    ).fetchall()

    if answers:
        overall_score = round(sum(a["overall_score"] for a in answers) / len(answers), 1)
    else:
        overall_score = 0.0

    performance_level = Config.performance_level(overall_score)

    conn.execute(
        "UPDATE interviews SET status = 'completed', overall_score = ?, performance_level = ?, "
        "completed_at = ? WHERE id = ?",
        (overall_score, performance_level, datetime.now().isoformat(), interview_id)
    )
    conn.commit()

    _check_achievements(conn, session["user_id"], overall_score)
    conn.commit()
    conn.close()

    return redirect(url_for("interview.report", interview_id=interview_id))


def _check_achievements(conn, user_id, latest_score):
    completed_count = conn.execute(
        "SELECT COUNT(*) AS c FROM interviews WHERE user_id = ? AND status = 'completed'", (user_id,)
    ).fetchone()["c"]

    badges_to_check = []
    if completed_count == 1:
        badges_to_check.append(("First Steps", "Completed your first mock interview."))
    if completed_count == 5:
        badges_to_check.append(("Consistent Learner", "Completed 5 mock interviews."))
    if completed_count == 10:
        badges_to_check.append(("Interview Veteran", "Completed 10 mock interviews."))
    if latest_score >= 90:
        badges_to_check.append(("Top Scorer", "Scored 90 or above in an interview."))

    for name, desc in badges_to_check:
        existing = conn.execute(
            "SELECT id FROM achievements WHERE user_id = ? AND badge_name = ?", (user_id, name)
        ).fetchone()
        if not existing:
            conn.execute(
                "INSERT INTO achievements (user_id, badge_name, badge_description) VALUES (?, ?, ?)",
                (user_id, name, desc)
            )


@interview_bp.route("/interview/<int:interview_id>/report")
@login_required
def report(interview_id):
    conn = get_connection()
    interview = _get_interview_or_404(conn, interview_id)

    answers = conn.execute(
        "SELECT ia.*, q.question AS q_text, q.ideal_answer, q.difficulty AS q_difficulty "
        "FROM interview_answers ia JOIN questions q ON ia.question_id = q.id "
        "WHERE ia.interview_id = ? ORDER BY ia.id",
        (interview_id,)
    ).fetchall()
    conn.close()

    return render_template("report.html", interview=interview, answers=answers)


@interview_bp.route("/interview/<int:interview_id>/report/pdf")
@login_required
def report_pdf(interview_id):
    conn = get_connection()
    interview = _get_interview_or_404(conn, interview_id)
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()

    rows = conn.execute(
        "SELECT ia.*, q.question AS q_text "
        "FROM interview_answers ia JOIN questions q ON ia.question_id = q.id "
        "WHERE ia.interview_id = ? ORDER BY ia.id",
        (interview_id,)
    ).fetchall()
    conn.close()

    answers = []
    for r in rows:
        answers.append({
            "question": r["q_text"],
            "user_answer": r["user_answer"],
            "grammar_score": r["grammar_score"],
            "keyword_score": r["keyword_score"],
            "similarity_score": r["similarity_score"],
            "completeness_score": r["completeness_score"],
            "overall_score": r["overall_score"],
            "strengths": (r["strengths"] or "").split(" | ") if r["strengths"] else [],
            "weaknesses": (r["weaknesses"] or "").split(" | ") if r["weaknesses"] else [],
            "suggestions": (r["suggestions"] or "").split(" | ") if r["suggestions"] else [],
        })

    filename = f"interview_report_{interview_id}_{uuid.uuid4().hex[:6]}.pdf"
    filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
    generate_interview_report(filepath, interview, user, answers)

    return send_file(filepath, as_attachment=True, download_name=f"Interview_Report_{interview_id}.pdf")


@interview_bp.route("/interview/history")
@login_required
def history():
    conn = get_connection()
    interviews = conn.execute(
        "SELECT * FROM interviews WHERE user_id = ? AND status = 'completed' ORDER BY completed_at DESC",
        (session["user_id"],)
    ).fetchall()
    conn.close()
    return render_template("history.html", interviews=interviews)


@interview_bp.route("/resume/upload", methods=["GET", "POST"])
@login_required
def resume_upload():
    if request.method == "POST":
        file = request.files.get("resume")
        if not file or file.filename == "":
            flash("Please choose a resume file to upload.", "error")
            return redirect(url_for("interview.resume_upload"))

        ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
        if ext not in Config.ALLOWED_RESUME_EXTENSIONS:
            flash("Only PDF or TXT resumes are supported.", "error")
            return redirect(url_for("interview.resume_upload"))

        filename = secure_filename(f"resume_{session['user_id']}_{uuid.uuid4().hex[:8]}.{ext}")
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)

        try:
            text = extract_text_from_resume(filepath)
            suggested_role, scores = suggest_role_from_resume(text)
        except Exception:
            flash("Could not read that resume file. Please try another file.", "error")
            return redirect(url_for("interview.resume_upload"))
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)

        flash(f"Based on your resume, we recommend practicing for: {suggested_role}", "success")
        return redirect(url_for("interview.setup", suggested_role=suggested_role))

    return render_template("resume_upload.html")
