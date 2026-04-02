from datetime import datetime

def create_user_document(name, email, password, role="viewer"):
    return {
        "name": name,
        "email": email,
        "password": password,
        "role": role,
        "is_active": True,
        "created_at": datetime.utcnow()
    }