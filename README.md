Online Food Ordering System (Django + MySQL)

Overview
- Web-based food ordering system with customer, restaurant owner, and admin roles.
- Includes extra modules for online reading (books) and videos.

Functional Scope (from requirements)
- Customer: registration/login, search restaurants/dishes, filter by food type, place orders, view order status, change password.
- Restaurant Owner: registration/login, manage restaurants, dishes (price/image/description), upload menu images, manage orders.
- Admin: dashboard, manage categories/food types, view orders/status, generate reports.
- Extras: online reading (books) and videos.

Setup (Local)
1) Create and activate a virtual environment.
2) Install dependencies:
   pip install -r requirements.txt
3) Create a MySQL database and user.
4) Configure environment variables (PowerShell example):
   $env:DB_NAME='ofs_db'
   $env:DB_USER='ofs_user'
   $env:DB_PASSWORD='your_password'
   $env:DB_HOST='127.0.0.1'
   $env:DB_PORT='3306'
5) Run migrations:
   python manage.py makemigrations
   python manage.py migrate
6) Create a superuser:
   python manage.py createsuperuser
7) Run the server:
   python manage.py runserver

Sample Data
- Seed sample users, restaurants, dishes, orders, books, and videos:
  python manage.py seed_data
- Default passwords for seeded users are: password123

Notes
- Media uploads (dish images, menu images, book covers) are stored under the media/ directory.
- MySQL settings are in ofs/settings.py and read from environment variables.
