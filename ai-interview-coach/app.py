import os
from flask import Flask, session

from config import Config
from database import init_db, get_connection

from routes.main_routes import main_bp
from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.interview_routes import interview_bp
from routes.profile_routes import profile_bp
from routes.admin_routes import admin_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.secret_key = Config.SECRET_KEY

    os.makedirs(os.path.dirname(Config.DATABASE_PATH), exist_ok=True)
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

    init_db(seed=True)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(interview_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(admin_bp)

    @app.context_processor
    def inject_globals():
        return {
            "current_user_name": session.get("full_name"),
            "is_logged_in": "user_id" in session,
            "is_admin": session.get("is_admin", False),
        }

    @app.errorhandler(404)
    def not_found(e):
        return "<h1 style='font-family:sans-serif;text-align:center;margin-top:100px;'>404 - Page Not Found " \
               "<br><a href='/'>Go Home</a></h1>", 404

    @app.errorhandler(500)
    def server_error(e):
        return "<h1 style='font-family:sans-serif;text-align:center;margin-top:100px;'>500 - Something went " \
               "wrong<br><a href='/'>Go Home</a></h1>", 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
