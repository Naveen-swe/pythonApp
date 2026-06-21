import hashlib
from functools import wraps
from flask import session, flash, redirect, url_for


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("site.login"))
        return f(*args, **kwargs)
    return decorated
