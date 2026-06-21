import psycopg2
from flask import Blueprint, render_template, request, flash

from services.auth_service import login_required
from services.user_service import *
from config import PER_PAGE

user_bp = Blueprint("users", __name__, url_prefix="/users")

# User Management
@user_bp.route("/users")
@login_required
def users():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        user_list, total = get_users_page(page, search)
    except psycopg2.OperationalError:
        flash("Could not fetch users.", "danger")
        user_list, total = [], 0

    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "users/list.html",
        user_list=user_list,
        page=page,
        total_pages=total_pages,
        total=total,
        search=search,
        active_tab="users",
    )