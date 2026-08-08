import os
import uuid
from collections import Counter

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename

from config import Config
from database import get_connection
from utils.decorators import login_required

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    conn = get_connection()
    user_id = session["user_id"]

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        if full_name:
            conn.execute("UPDATE users SET full_name = ? WHERE id = ?", (full_name, user_id))
            session["full_name"] = full_name

        file = request.files.get("profile_pic")
        if file and file.filename:
            ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
            if ext in Config.ALLOWED_IMAGE_EXTENSIONS:
                filename = secure_filename(f"avatar_{user_id}_{uuid.uuid4().hex[:8]}.{ext}")
                filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
                file.save(filepath)
                conn.execute("UPDATE users SET profile_pic = ? WHERE id = ?", (filename, user_id))
            else:
                flash("Profile picture must be a PNG, JPG, JPEG, or GIF file.", "error")

        conn.commit()
        flash("Profile updated successfully.", "success")

    user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    interviews = conn.execute(
        "SELECT * FROM interviews WHERE user_id = ? AND status = 'completed'", (user_id,)
    ).fetchall()

    answers = conn.execute("""
        SELECT ia.*, q.role, q.keywords FROM interview_answers ia
        JOIN questions q ON ia.question_id = q.id
        JOIN interviews i ON ia.interview_id = i.id
        WHERE i.user_id = ? AND i.status = 'completed'
    """, (user_id,)).fetchall()

    achievements = conn.execute(
        "SELECT * FROM achievements WHERE user_id = ? ORDER BY earned_at DESC", (user_id,)
    ).fetchall()

    conn.close()

    best_score = max((i["overall_score"] for i in interviews), default=0)
    total_interviews = len(interviews)

    # Determine strongest / weakest keyword topics from missing/matched keywords
    matched_counter = Counter()
    missing_counter = Counter()
    for a in answers:
        for kw in (a["matched_keywords"] or "").split(","):
            kw = kw.strip()
            if kw:
                matched_counter[kw] += 1
        for kw in (a["missing_keywords"] or "").split(","):
            kw = kw.strip()
            if kw:
                missing_counter[kw] += 1

    strongest_topics = [kw for kw, _ in matched_counter.most_common(5)]
    weakest_topics = [kw for kw, _ in missing_counter.most_common(5)]

    return render_template(
        "profile.html",
        user=user,
        best_score=best_score,
        total_interviews=total_interviews,
        strongest_topics=strongest_topics,
        weakest_topics=weakest_topics,
        achievements=achievements,
    )
