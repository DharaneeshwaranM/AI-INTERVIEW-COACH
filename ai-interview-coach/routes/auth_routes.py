import bcrypt
import re
from datetime import date, timedelta
from flask import Blueprint, render_template, request, redirect, url_for, session, flash

from database import get_connection

auth_bp = Blueprint("auth", __name__)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not full_name or not email or not password:
            flash("All fields are required.", "error")
            return render_template("register.html")

        if not EMAIL_RE.match(email):
            flash("Please enter a valid email address.", "error")
            return render_template("register.html")

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "error")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        conn = get_connection()
        existing = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if existing:
            conn.close()
            flash("An account with this email already exists.", "error")
            return render_template("register.html")

        pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        conn.execute(
            "INSERT INTO users (full_name, email, password_hash) VALUES (?, ?, ?)",
            (full_name, email, pw_hash)
        )
        conn.commit()
        conn.close()

        flash("Account created successfully! Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_connection()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()

        if not user or not bcrypt.checkpw(password.encode("utf-8"), user["password_hash"].encode("utf-8")):
            flash("Invalid email or password.", "error")
            return render_template("login.html")

        session["user_id"] = user["id"]
        session["full_name"] = user["full_name"]
        session["is_admin"] = bool(user["is_admin"])

        _update_streak(user["id"])

        flash(f"Welcome back, {user['full_name']}!", "success")
        if user["is_admin"]:
            return redirect(url_for("admin.admin_dashboard"))
        return redirect(url_for("dashboard.dashboard"))

    return render_template("login.html")


def _update_streak(user_id):
    conn = get_connection()
    user = conn.execute("SELECT streak_count, last_active_date FROM users WHERE id = ?", (user_id,)).fetchone()
    today = date.today()
    new_streak = 1
    if user["last_active_date"]:
        try:
            last_date = date.fromisoformat(user["last_active_date"])
            if last_date == today:
                new_streak = user["streak_count"]
            elif last_date == today - timedelta(days=1):
                new_streak = user["streak_count"] + 1
        except ValueError:
            new_streak = 1
    conn.execute(
        "UPDATE users SET streak_count = ?, last_active_date = ? WHERE id = ?",
        (new_streak, today.isoformat(), user_id)
    )
    conn.commit()
    conn.close()


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("main.index"))
