Prerequisites
Python 3.8+
pip
virtualenv (recommended)
SQLite


Installation


Create a virtual environment
python3 -m venv venv
source venv/bin/activate


Install dependencies
pip install -r requirements.txt

Apply migrations

python manage.py makemigrations
python manage.py migrate

python manage.py runserver


Open your browser and visit: http://127.0.0.1:8000/login/

User : user:userpass | admin|adminpass



Endpoint: /api/product_logs/

Access: Admin users only

Filters:

from: Start date in YYYY-MM-DD format

to: End date in YYYY-MM-DD format

Examples:

GET /api/product_logs/                         -> All logs
GET /api/product_logs/?from=2025-08-01        -> Logs from Aug 1, 2025
GET /api/product_logs/?to=2025-08-28          -> Logs up to Aug 28, 2025
GET /api/product_logs/?from=2025-08-01&to=2025-08-28 -> Logs in date range


Response (JSON):

[
  {
    "id": 1,
    "product": 5,
    "product_title": "Laptop",
    "user": 1,
    "user_name": "admin",
    "action": "create",
    "timestamp": "2025-08-28T15:00:00Z"
  }
]
