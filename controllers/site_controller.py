import time
import psycopg2
from flask import Blueprint, render_template, request, redirect, url_for, session, flash

from database.db import get_db
from models.user import fetch_user_with_role
from services.auth_service import sha256, login_required
from utils.validators import validate_signup

site_bp = Blueprint("site", __name__)


@site_bp.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("site.dashboard"))
    return redirect(url_for("site.login"))


@site_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("site.dashboard"))

    if request.method == "POST":
        user_id  = request.form["username"].strip()
        password = request.form["password"]

        try:
            conn = get_db()
            cur  = conn.cursor()
            cur.execute(
                'SELECT * FROM "TTS_USER" WHERE "ID" = %s AND "STATUS" = %s',
                (user_id, "A"),
            )
            user = cur.fetchone()

            role_name = None
            if user:
                cur.execute(
                    '''SELECT r."NAME" FROM "TTS_USER_ROLE_MAP" m
                       JOIN "TTS_ROLE" r ON r."ID" = m."ROLE_ID"
                       WHERE m."USER_ID" = %s LIMIT 1''',
                    (user_id,),
                )
                role_row = cur.fetchone()
                role_name = role_row["NAME"] if role_row else None

            cur.close()
            conn.close()
        except psycopg2.OperationalError:
            flash("Database connection failed.", "danger")
            return render_template("login.html")

        if user and user["PASSWORD"] == sha256(password):
            session["user_id"]       = user["ID"]
            session["loc_id"]        = user["LOC_ID"]
            session["user_name"]     = f"{user['FIRST_NAME'] or ''} {user['LAST_NAME'] or ''}".strip() or user["ID"]
            session["role_name"]     = role_name or ""
            session["is_admin"]      = user["LOC_ID"] == "1"
            session["last_activity"] = time.time()
            flash(f"Welcome, {session['user_name']}!", "success")
            return redirect(url_for("site.dashboard"))

        flash("Invalid User ID or password.", "danger")

    return render_template("login.html")


@site_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if "user_id" in session:
        return redirect(url_for("site.dashboard"))

    if request.method == "POST":
        user_id    = request.form["username"].strip()
        first_name = request.form["first_name"].strip()
        last_name  = request.form["last_name"].strip()
        email      = request.form["email"].strip().lower()
        mobile     = request.form["mobile"].strip()
        password   = request.form["password"]
        confirm    = request.form["confirm_password"]

        error = validate_signup(user_id, password, confirm)
        if error:
            flash(error, "danger")
            return render_template("signup.html")

        try:
            conn = get_db()
            cur  = conn.cursor()
            cur.execute(
                '''INSERT INTO "TTS_USER"
                   ("ID","FIRST_NAME","LAST_NAME","EMAIL_ID","MOBILE_NUMBER","PASSWORD","IS_ACTIVE","STATUS","CREATED_ON")
                   VALUES (%s,%s,%s,%s,%s,%s,'Y','A',NOW())''',
                (user_id, first_name, last_name, email, mobile, sha256(password)),
            )
            conn.commit()
            cur.close()
            conn.close()
        except psycopg2.errors.UniqueViolation:
            flash("User ID already exists.", "danger")
            return render_template("signup.html")
        except psycopg2.OperationalError:
            flash("Database connection failed.", "danger")
            return render_template("signup.html")

        session["user_id"]       = user_id
        session["user_name"]     = f"{first_name} {last_name}".strip() or user_id
        session["role_name"]     = ""
        session["last_activity"] = time.time()
        flash("Account created successfully!", "success")
        return redirect(url_for("site.dashboard"))

    return render_template("signup.html")


@site_bp.route("/dashboard")
@login_required
def dashboard():
    try:
        conn = get_db()
        cur  = conn.cursor()
        user = fetch_user_with_role(cur, session["user_id"])
        cur.close()
        conn.close()
    except psycopg2.OperationalError:
        flash("Could not fetch user details.", "danger")
        return redirect(url_for("site.login"))

    return render_template("dashboard.html", user=user, active_tab="dashboard")


@site_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("site.login"))
