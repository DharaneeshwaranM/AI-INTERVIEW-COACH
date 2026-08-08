from flask import Blueprint, render_template, session
from database import get_connection
from utils.decorators import login_required

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def dashboard():
    conn = get_connection()
    user_id = session["user_id"]

    interviews = conn.execute(
        "SELECT * FROM interviews WHERE user_id = ? AND status = 'completed' ORDER BY completed_at DESC",
        (user_id,)
    ).fetchall()

    total_interviews = len(interviews)
    avg_score = round(sum(i["overall_score"] for i in interviews) / total_interviews, 1) if total_interviews else 0
    best_score = max((i["overall_score"] for i in interviews), default=0)

    recent = interviews[:5]

    # score trend for chart (oldest -> newest, last 10)
    trend = list(reversed(interviews[:10]))
    trend_labels = [str(i["completed_at"])[5:16] if i["completed_at"] else "" for i in trend]
    trend_scores = [i["overall_score"] for i in trend]

    # role-wise average performance
    role_perf = {}
    for i in interviews:
        role_perf.setdefault(i["role"], []).append(i["overall_score"])
    role_perf_avg = {r: round(sum(v) / len(v), 1) for r, v in role_perf.items()}

    user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    in_progress = conn.execute(
        "SELECT * FROM interviews WHERE user_id = ? AND status = 'in_progress' ORDER BY started_at DESC LIMIT 1",
        (user_id,)
    ).fetchone()

    conn.close()

    return render_template(
        "dashboard.html",
        total_interviews=total_interviews,
        avg_score=avg_score,
        best_score=best_score,
        recent=recent,
        trend_labels=trend_labels,
        trend_scores=trend_scores,
        role_perf_avg=role_perf_avg,
        user=user,
        in_progress=in_progress,
    )


@dashboard_bp.route("/leaderboard")
@login_required
def leaderboard():
    conn = get_connection()
    rows = conn.execute("""
        SELECT u.full_name, u.streak_count, COUNT(i.id) AS total, AVG(i.overall_score) AS avg_score,
               MAX(i.overall_score) AS best_score
        FROM users u
        JOIN interviews i ON i.user_id = u.id AND i.status = 'completed'
        WHERE u.is_admin = 0
        GROUP BY u.id
        ORDER BY avg_score DESC
        LIMIT 20
    """).fetchall()
    conn.close()
    return render_template("leaderboard.html", rows=rows)
