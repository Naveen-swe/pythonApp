import os
import time
from flask import Flask, session, redirect, url_for, request, flash
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

_SESSION_TIMEOUT = 30 * 60  # 30 minutes in seconds
_EXEMPT = {"site.login", "site.logout", "site.signup", "static"}


def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ["SECRET_KEY"]

    from controllers.site_controller import site_bp
    from controllers.user_controller import user_bp
    from controllers.location_controller import location_bp

    app.register_blueprint(site_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(location_bp)

    @app.before_request
    def enforce_session_timeout():
        if request.endpoint in _EXEMPT or request.endpoint is None:
            return
        if "user_id" not in session:
            return
        if time.time() - session.get("last_activity", 0) > _SESSION_TIMEOUT:
            session.clear()
            flash("Your session has expired. Please log in again.", "warning")
            return redirect(url_for("site.login"))
        session["last_activity"] = time.time()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
