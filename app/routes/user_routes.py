from flask import Blueprint, request
from app.controllers.user_controller import create_user

user_bp = Blueprint('users', __name__)

@user_bp.route('/users', methods=['POST'])
def create_user_route():
    data = request.get_json()
    response, status = create_user(data)
    return response, status