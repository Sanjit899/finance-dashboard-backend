from flask import Blueprint
from app.middleware.auth_middleware import token_required
from app.middleware.role_middleware import roles_required

test_bp = Blueprint('test', __name__)

@test_bp.route('/secure-test')
@token_required
@roles_required(["admin"])
def secure_test():
    return {"message": "Admin access granted ✅"}