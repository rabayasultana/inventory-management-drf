# Inventory Management System

A simple Django REST Framework Inventory Management System with a complete web UI.

## Features

- Custom User model using `AbstractUser` and a custom manager
- User profile view/update
- Customer Category CRUD
- Customer CRUD
- Product CRUD
- Invoice CRUD
- Automatic invoice total calculation
- Automatic stock reduction when an invoice is created
- Stock restoration when an invoice is deleted
- Serializer field-level validation
- Permission classes
- JWT + Session authentication for REST APIs
- Invoice summary/report
- Django Admin
- SQLite database
- Dashboard/web UI for demonstrating all functionality
- REST API endpoint navigation from the dashboard

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open the web UI:

`http://127.0.0.1:8000/`

Open Django Admin:

`http://127.0.0.1:8000/admin/`

API base URL:

`http://127.0.0.1:8000/api/`

## Optional Demo Data

After migration:

```bash
python seed_demo.py
```

This creates sample customers, categories, products and a demo user.

Demo user:

- Username: `demo`
- Password: `demo1234`

## Web UI

The home page contains clickable navigation for:

- Dashboard
- User Profile
- Customer Categories
- Customers
- Products
- Invoices
- Invoice Summary
- Django Admin

Each section has working list/create/edit/delete functionality where applicable.

## REST APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET/PATCH | `/api/profile/` | View/update logged-in user's profile |
| GET/POST | `/api/customer-categories/` | Customer category list/create |
| GET/PUT/PATCH/DELETE | `/api/customer-categories/<id>/` | Category CRUD |
| GET/POST | `/api/customers/` | Customer list/create |
| GET/PUT/PATCH/DELETE | `/api/customers/<id>/` | Customer CRUD |
| GET/POST | `/api/products/` | Product list/create |
| GET/PUT/PATCH/DELETE | `/api/products/<id>/` | Product CRUD |
| GET/POST | `/api/invoices/` | Invoice list/create |
| GET/PUT/PATCH/DELETE | `/api/invoices/<id>/` | Invoice CRUD |
| GET | `/api/reports/invoice-summary/` | Invoice report |

## Permissions

All API endpoints require authentication.

- Authenticated users can read data.
- Staff users can create/update/delete customer categories, customers, products and invoices.
- A logged-in user can view/update their own profile.

## Database

The project uses SQLite by default:

```text
db.sqlite3
```

Run:

```bash
python manage.py migrate
```

to create the database tables.

## GitHub Submission

After testing:

```bash
git init
git add .
git commit -m "Complete inventory management system assignment"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Do not commit the virtual environment:

```text
venv/
__pycache__/
*.pyc
db.sqlite3
```
