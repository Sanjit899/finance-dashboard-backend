from app.config.db import financial_records_collection
from app.models.finance_model import create_financial_record
from datetime import datetime
def add_record(data, user):
    if not isinstance(data, dict):
        return {"error": "Invalid input format"}, 400

    try:
        amount = float(data.get("amount"))
    except:
        return {"error": "Amount must be a number"}, 400

    record_type = data.get("type")
    category = data.get("category")
    date = data.get("date")

    if record_type not in ["income", "expense"]:
        return {"error": "Invalid type"}, 400

    if not category or not date:
        return {"error": "Missing fields"}, 400

    record = create_financial_record(data, user["user_id"])
    result = financial_records_collection.insert_one(record)

    return {
        "message": "Record added",
        "id": str(result.inserted_id)
    }, 201


def get_records(user):
    records = list(financial_records_collection.find({"user_id": user["user_id"]}))

    for r in records:
        r["_id"] = str(r["_id"])

    return records, 200