from flask import Blueprint, render_template, session, redirect, url_for
from config import Config

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    if "user_id" in session:
        if session.get("is_admin"):
            return redirect(url_for("admin.admin_dashboard"))
        return redirect(url_for("dashboard.dashboard"))
    return render_template("index.html", roles=Config.JOB_ROLES, companies=Config.COMPANIES)
