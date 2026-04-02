from app.config.db import financial_records_collection
from bson.son import SON


# =========================================
# 📊 Step 8.1: Dashboard Summary
# =========================================
def get_dashboard_summary(user):
    user_id = user["user_id"]

    pipeline = [
        {"$match": {"user_id": user_id}},
        {
            "$group": {
                "_id": "$type",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    result = list(financial_records_collection.aggregate(pipeline))

    income = 0
    expense = 0

    for item in result:
        if item["_id"] == "income":
            income = item["total"]
        elif item["_id"] == "expense":
            expense = item["total"]

    return {
        "success": True,
        "data": {
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        }
    }, 200


# =========================================
# 📂 Step 8.2: Category-wise Summary
# =========================================
def get_category_summary(user):
    user_id = user["user_id"]

    pipeline = [
        {"$match": {"user_id": user_id}},
        {
            "$group": {
                "_id": "$category",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    result = list(financial_records_collection.aggregate(pipeline))

    return {
        "success": True,
        "data": result
    }, 200


# =========================================
# 📅 Step 8.3: Monthly Trends
# =========================================
def get_monthly_trends(user):
    user_id = user["user_id"]

    pipeline = [
        {"$match": {"user_id": user_id}},
        {
            "$group": {
                "_id": {"$substr": ["$date", 0, 7]},
                "total": {"$sum": "$amount"}
            }
        },
        {"$sort": SON([("_id", 1)])}
    ]

    result = list(financial_records_collection.aggregate(pipeline))

    return {
        "success": True,
        "data": result
    }, 200


# =========================================
# 🧾 Step 8.4: Recent Transactions
# =========================================
def get_recent_transactions(user):
    user_id = user["user_id"]

    records = list(
        financial_records_collection
        .find({"user_id": user_id})
        .sort("created_at", -1)
        .limit(5)
    )

    for r in records:
        r["_id"] = str(r["_id"])

    return {
        "success": True,
        "data": records
    }, 200