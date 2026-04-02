from flask import Blueprint, request
from app.controllers.finance_controller import add_record, get_records
from app.middleware.auth_middleware import token_required
from app.middleware.role_middleware import roles_required

finance_bp = Blueprint('finance', __name__)

# Add record (Admin + Analyst)
@finance_bp.route('/records', methods=['POST'])
@token_required
@roles_required(["admin", "analyst"])
def create_record():
    data = request.get_json()
    user = request.user
    response, status = add_record(data, user)
    return response, status


# Get records (All roles)
@finance_bp.route('/records', methods=['GET'])
@token_required
@roles_required(["admin", "analyst", "viewer"])
def fetch_records():
    user = request.user
    response, status = get_records(user)
    return response, status