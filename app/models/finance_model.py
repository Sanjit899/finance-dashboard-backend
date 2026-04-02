from datetime import datetime

def create_financial_record(data, user_id):
    return {
        "user_id": user_id,
        "amount": data.get("amount"),
        "type": data.get("type"),
        "category": data.get("category"),
        "date": data.get("date"),
        "notes": data.get("notes", ""),
        "created_at": datetime.utcnow()
    }