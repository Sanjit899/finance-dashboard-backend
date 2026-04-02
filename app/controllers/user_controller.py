from app.config.db import users_collection
from app.models.user_model import create_user_document
from app.utils.constants import ROLES
from app.utils.security import hash_password

def create_user(data):
    name = data.get("name")
    email = data.get("email")
    raw_password = data.get("password")
    password = hash_password(raw_password)
    role = data.get("role", "viewer")

    # Validation
    if not name or not email or not password:
        return {"error": "Missing required fields"}, 400

    if role not in ROLES:
        return {"error": "Invalid role"}, 400

    # Check if user already exists
    if users_collection.find_one({"email": email}):
        return {"error": "User already exists"}, 409

    user_doc = create_user_document(name, email, password, role)
    result = users_collection.insert_one(user_doc)

    return {
        "message": "User created",
        "user_id": str(result.inserted_id)
    }, 201