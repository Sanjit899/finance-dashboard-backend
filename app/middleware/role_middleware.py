from functools import wraps
from flask import request, jsonify

def roles_required(allowed_roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            user = getattr(request, "user", None)

            if not user:
                return jsonify({"error": "Unauthorized"}), 401

            if user.get("role") not in allowed_roles:
                return jsonify({"error": "Forbidden: insufficient permissions"}), 403

            return f(*args, **kwargs)
        return wrapper
    return decorator