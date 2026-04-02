from app.config.db import users_collection
from app.utils.security import check_password
from app.utils.jwt_handler import generate_token

def login_user(data):
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return {"error": "Email and password required"}, 400

    user = users_collection.find_one({"email": email})

    if not user:
        return {"error": "Invalid credentials"}, 401

    if not check_password(password, user["password"]):
        return {"error": "Invalid credentials"}, 401

    if not user.get("is_active", True):
        return {"error": "User is inactive"}, 403

    token = generate_token(user)

    return {
        "message": "Login successful",
        "token": token
    }, 200