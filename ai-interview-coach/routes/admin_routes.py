from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import get_connection
from utils.decorators import admin_required
from config import Config

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
@admin_required
def admin_dashboard():
    conn = get_connection()
    total_users = conn.execute("SELECT COUNT(*) AS c FROM users WHERE is_admin = 0").fetchone()["c"]
    total_questions = conn.execute("SELECT COUNT(*) AS c FROM questions").fetchone()["c"]
    total_interviews = conn.execute("SELECT COUNT(*) AS c FROM interviews WHERE status='completed'").fetchone()["c"]
    avg_score_row = conn.execute(
        "SELECT AVG(overall_score) AS avg_score FROM interviews WHERE status='completed'"
    ).fetchone()
    avg_score = round(avg_score_row["avg_score"], 1) if avg_score_row["avg_score"] else 0

    role_counts = conn.execute("""
        SELECT role, COUNT(*) AS c FROM interviews WHERE status='completed' GROUP BY role ORDER BY c DESC
    """).fetchall()

    recent_interviews = conn.execute("""
        SELECT i.*, u.full_name FROM interviews i
        JOIN users u ON i.user_id = u.id
        WHERE i.status = 'completed'
        ORDER BY i.completed_at DESC LIMIT 10
    """).fetchall()

    conn.close()
    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_questions=total_questions,
        total_interviews=total_interviews,
        avg_score=avg_score,
        role_counts=role_counts,
        recent_interviews=recent_interviews,
    )


@admin_bp.route("/users")
@admin_required
def manage_users():
    conn = get_connection()
    users = conn.execute("""
        SELECT u.*, COUNT(i.id) AS interview_count, AVG(i.overall_score) AS avg_score
        FROM users u
        LEFT JOIN interviews i ON i.user_id = u.id AND i.status = 'completed'
        WHERE u.is_admin = 0
        GROUP BY u.id
        ORDER BY u.created_at DESC
    """).fetchall()
    conn.close()
    return render_template("admin_users.html", users=users)


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete_user(user_id):
    conn = get_connection()
    conn.execute("DELETE FROM users WHERE id = ? AND is_admin = 0", (user_id,))
    conn.commit()
    conn.close()
    flash("User deleted successfully.", "success")
    return redirect(url_for("admin.manage_users"))


@admin_bp.route("/questions")
@admin_required
def manage_questions():
    role_filter = request.args.get("role", "")
    conn = get_connection()
    if role_filter:
        questions = conn.execute(
            "SELECT * FROM questions WHERE role = ? ORDER BY id DESC", (role_filter,)
        ).fetchall()
    else:
        questions = conn.execute("SELECT * FROM questions ORDER BY id DESC").fetchall()
    conn.close()
    return render_template(
        "admin_questions.html", questions=questions, roles=Config.JOB_ROLES,
        difficulties=Config.DIFFICULTIES, companies=Config.COMPANIES, role_filter=role_filter
    )


@admin_bp.route("/questions/add", methods=["POST"])
@admin_required
def add_question():
    role = request.form.get("role")
    difficulty = request.form.get("difficulty")
    question = request.form.get("question", "").strip()
    ideal_answer = request.form.get("ideal_answer", "").strip()
    keywords = request.form.get("keywords", "").strip()
    company = request.form.get("company") or "General"

    if not (role and difficulty and question and ideal_answer and keywords):
        flash("All fields are required to add a question.", "error")
        return redirect(url_for("admin.manage_questions"))

    conn = get_connection()
    conn.execute(
        "INSERT INTO questions (role, difficulty, question, ideal_answer, keywords, company) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (role, difficulty, question, ideal_answer, keywords, company)
    )
    conn.commit()
    conn.close()
    flash("Question added successfully.", "success")
    return redirect(url_for("admin.manage_questions"))


@admin_bp.route("/questions/<int:question_id>/edit", methods=["POST"])
@admin_required
def edit_question(question_id):
    role = request.form.get("role")
    difficulty = request.form.get("difficulty")
    question = request.form.get("question", "").strip()
    ideal_answer = request.form.get("ideal_answer", "").strip()
    keywords = request.form.get("keywords", "").strip()
    company = request.form.get("company") or "General"

    conn = get_connection()
    conn.execute(
        "UPDATE questions SET role=?, difficulty=?, question=?, ideal_answer=?, keywords=?, company=? "
        "WHERE id=?",
        (role, difficulty, question, ideal_answer, keywords, company, question_id)
    )
    conn.commit()
    conn.close()
    flash("Question updated successfully.", "success")
    return redirect(url_for("admin.manage_questions"))


@admin_bp.route("/questions/<int:question_id>/delete", methods=["POST"])
@admin_required
def delete_question(question_id):
    conn = get_connection()
    conn.execute("DELETE FROM questions WHERE id = ?", (question_id,))
    conn.commit()
    conn.close()
    flash("Question deleted successfully.", "success")
    return redirect(url_for("admin.manage_questions"))


@admin_bp.route("/results")
@admin_required
def view_results():
    conn = get_connection()
    results = conn.execute("""
        SELECT i.*, u.full_name, u.email FROM interviews i
        JOIN users u ON i.user_id = u.id
        WHERE i.status = 'completed'
        ORDER BY i.completed_at DESC
    """).fetchall()
    conn.close()
    return render_template("admin_results.html", results=results)
