# Expense Tracker API

A secure and scalable Expense Tracker REST API built using Django REST Framework and MySQL with JWT Authentication.

This project allows users to securely manage their income and expenses, track financial summaries, filter transactions, and analyze spending patterns.

---

# Features

## Authentication
- User Registration API
- JWT Login Authentication
- Protected Routes using JWT Tokens
- Access & Refresh Token Support

---

## Transaction Management
- Create Transactions
- View User-Specific Transactions
- Update Transactions
- Delete Transactions
- Secure Ownership Handling

---

## Financial Analytics
- Total Income Summary
- Total Expense Summary
- Balance Calculation
- Category-Wise Expense Breakdown

---

## Filtering Support
- Filter by Category
- Filter by Transaction Type
- Filter by Date Range

Example:

```http
/api/transactions/?category=Food&type=expense
```

```http
/api/transactions/?start_date=2026-05-01&end_date=2026-05-31
```

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend Language |
| Django | Backend Framework |
| Django REST Framework | REST API Development |
| MySQL | Database |
| JWT (SimpleJWT) | Authentication |
| Git & GitHub | Version Control |

---

# Project Structure

```text
expense_tracker/
│
├── api/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│
├── expense_tracker/
│   ├── settings.py
│   ├── urls.py
│
├── requirements.txt
├── manage.py
├── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/raihanshrff/expense-tracker-api.git
```

---

## 2. Navigate into Project

```bash
cd expense-tracker-api
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Database Setup

Create a MySQL database:

```sql
CREATE DATABASE expense_tracker_db;
```

Update your `settings.py` database configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'expense_tracker_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

---

# Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# Run Development Server

```bash
python manage.py runserver
```

Server runs at:

```text
http://127.0.0.1:8000/
```

---

# Authentication

This API uses JWT Authentication.

After login, include access token in headers:

```http
Authorization: Bearer <your_access_token>
```

---

# API Endpoints

# Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register/` | Register User |
| POST | `/api/login/` | Login User |
| POST | `/api/token/refresh/` | Refresh Access Token |

---

# Transaction APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/transactions/` | List Transactions |
| POST | `/api/transactions/` | Create Transaction |
| GET | `/api/transactions/<id>/` | Retrieve Transaction |
| PUT | `/api/transactions/<id>/` | Full Update |
| PATCH | `/api/transactions/<id>/` | Partial Update |
| DELETE | `/api/transactions/<id>/` | Delete Transaction |

---

# Summary API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/summary/` | Financial Summary |

---

# Example Transaction Request

```json
{
    "title": "Pizza",
    "amount": 250,
    "category": "Food",
    "type": "expense",
    "date": "2026-05-18"
}
```

---

# Example Summary Response

```json
{
    "success": true,
    "message": "Summary fetched successfully",
    "data": {
        "income": 50000,
        "expense": 20000,
        "balance": 30000,
        "category_breakdown": [
            {
                "category": "Food",
                "total": 5000
            },
            {
                "category": "Travel",
                "total": 3000
            }
        ]
    }
}
```

---

# Automated Testing

Run all API tests:

```bash
python manage.py test
```

Tests include:
- Authentication Testing
- JWT Testing
- Protected Route Testing
- Transaction CRUD Testing
- Validation Testing

---

# Security Features

- JWT Protected APIs
- User-Specific Querysets
- Backend Validation
- Secure Password Hashing
- Read-Only User Ownership
- Protected Financial Calculations

---

# Future Improvements

- Frontend Dashboard
- Chart.js Analytics
- Monthly Reports
- CSV/PDF Export
- Docker Support
- Deployment on Render
- Frontend Deployment on Netlify

---

# Learning Outcomes

This project helped in understanding:

- Django ORM
- REST API Architecture
- JWT Authentication
- CRUD Operations
- Serializer Validation
- Database Relationships
- Aggregation & Grouping
- Query Filtering
- Automated API Testing
- Git & GitHub Workflow

---

# Author

Raihan Shariff

Backend Developer | Django REST Framework | Python

---

# License

This project is built for learning and portfolio purposes.