# 💰 Finance Data Processing & Access Control System

## 📌 Overview

This project is a backend-driven Finance Management System designed to handle financial records, enforce role-based access control, and provide dashboard-level analytics.

It demonstrates backend architecture, API design, data modeling, and access control using Flask and MongoDB.

---

## 🎯 Objective

The goal of this project is to:

* Design a clean and modular backend system
* Implement role-based access control
* Manage financial data efficiently
* Provide aggregated analytics for dashboards
* Handle real-world backend concerns like validation and error handling

---

## 🛠️ Tech Stack

| Layer    | Technology              |
| -------- | ----------------------- |
| Backend  | Flask (Python)          |
| Database | MongoDB (Local)         |
| Frontend | HTML, CSS, JavaScript   |
| Auth     | JWT (JSON Web Tokens)   |
| Tools    | VS Code, Thunder Client |

---

## 🧱 Project Architecture

The project follows a **modular backend architecture**:

```
finance-backend/
│
├── app/
│   ├── config/        # DB connection
│   ├── models/        # Database logic
│   ├── controllers/   # Business logic
│   ├── routes/        # API routes
│   ├── middleware/    # Auth & role checks
│
├── venv/
├── run.py             # Entry point
├── .env               # Environment variables
└── README.md
```

---

## 👥 User Roles & Permissions

| Role    | Permissions                |
| ------- | -------------------------- |
| Viewer  | View dashboard only        |
| Analyst | View records + analytics   |
| Admin   | Full access (CRUD + users) |

### 🔐 Access Control

* Implemented using **custom middleware decorators**
* Each route checks:

  * Authentication (JWT)
  * Authorization (role-based)

---

## 🔑 Authentication (JWT)

* Users login via `/login`
* Server returns a JWT token
* Token must be included in headers:

```
Authorization: Bearer <token>
```

---

## 📊 Features

### 1. User Management

* Create users
* Assign roles
* Activate/deactivate users

---

### 2. Financial Records

Each record contains:

* amount
* type (income / expense)
* category
* date
* notes

#### Supported Operations:

* Create record
* View records
* Update record
* Delete record
* Filter by:

  * date
  * category
  * type

---

### 3. Dashboard APIs

* Total income
* Total expenses
* Net balance
* Category-wise summary
* Monthly trends
* Recent transactions

👉 Implemented using **MongoDB aggregation pipelines**

---

### 4. Validation & Error Handling

* Input validation for required fields
* Proper HTTP status codes:

  * 200 → success
  * 400 → bad request
  * 401 → unauthorized
  * 403 → forbidden
  * 500 → server error
* Clear JSON error responses

---

## 🗄️ Database Design

### Collection: `users`

```json
{
  "_id": ObjectId,
  "email": "user@example.com",
  "password": "hashed_password",
  "role": "admin",
  "status": "active"
}
```

---

### Collection: `financial_records`

```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "amount": 1000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-02",
  "notes": "Monthly salary",
  "created_at": ISODate
}
```

---

## ⚙️ Setup Instructions (Run Locally)

### 1. Clone Repository

```
git clone <your-repo-link>
cd finance-backend
```

---

### 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

### 4. Setup Environment Variables

Create `.env` file:

```
SECRET_KEY=super_secret_key_that_is_longer_than_32_characters_12345
MONGO_URI=mongodb://localhost:27017/
```

---

### 5. Start MongoDB

Make sure MongoDB is running locally.

---

### 6. Run Server

```
python run.py
```

Server runs on:

```
http://127.0.0.1:5000
```

---

## 🧪 API Testing

Use:

* Thunder Client (VS Code)
* Postman

---

### Example: Login

```
POST /login
```

```json
{
  "email": "test@gmail.com",
  "password": "123456"
}
```

---

### Example: Dashboard

```
GET /dashboard/summary
```

Headers:

```
Authorization: Bearer <token>
```

---

## 🧠 Assumptions Made

* Authentication is JWT-based
* MongoDB is locally available
* Password hashing is simplified (can be improved)
* Roles are predefined (Viewer, Analyst, Admin)

---

## 🚀 Optional Enhancements

* Pagination for records
* Search functionality
* API documentation (Swagger)
* AI-based spending insights
* Deployment (Render / AWS)

---

## 🧩 Challenges Solved

* Role-based access control using decorators
* MongoDB aggregation for analytics
* Token-based authentication flow
* Backend–frontend data consistency

---

## 🎯 Evaluation Mapping

| Criteria       | Covered                |
| -------------- | ---------------------- |
| Backend Design | ✅ Modular architecture |
| Logic          | ✅ Role-based access    |
| Functionality  | ✅ Full APIs            |
| Code Quality   | ✅ Clean structure      |
| Database       | ✅ Proper schema        |
| Validation     | ✅ Implemented          |
| Documentation  | ✅ This README          |
| Extra Effort   | ✅ JWT + Dashboard      |

---

## 👨‍💻 Author

Sanjit Kumar

---

## 📌 Final Note

This project demonstrates backend engineering fundamentals including API design, data handling, access control, and system structure.

It is designed to be clear, maintainable, and easily extendable.

Here is my  Linkedln account link this project video is here you can watch how this project is work :https://www.linkedin.com/in/sanjit-kumar-2278ba382/
