from flask import Blueprint, request
from app.middleware.auth_middleware import token_required
from app.middleware.role_middleware import roles_required
from app.controllers.dashboard_controller import (
    get_dashboard_summary,
    get_category_summary,
    get_monthly_trends,
    get_recent_transactions
)

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard/summary', methods=['GET'])
@token_required
@roles_required(["admin", "analyst"])
def summary():
    return get_dashboard_summary(request.user)


@dashboard_bp.route('/dashboard/category', methods=['GET'])
@token_required
@roles_required(["admin", "analyst"])
def category():
    return get_category_summary(request.user)


@dashboard_bp.route('/dashboard/trends', methods=['GET'])
@token_required
@roles_required(["admin", "analyst"])
def trends():
    return get_monthly_trends(request.user)


@dashboard_bp.route('/dashboard/recent', methods=['GET'])
@token_required
@roles_required(["admin", "analyst", "viewer"])
def recent():
    return get_recent_transactions(request.user)