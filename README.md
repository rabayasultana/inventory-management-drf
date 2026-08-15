# Inventory Management System

A simple Django REST Framework Inventory Management System with a web UI.

## Features

- Custom User model using `AbstractUser` and custom manager
- User Profile Management
- Customer Category CRUD
- Customer CRUD
- Product CRUD
- Invoice CRUD
- Invoice total calculation
- Automatic stock reduction
- Serializer field-level validation
- Permission classes
- JWT + Session authentication
- Invoice Summary/Report
- Django Admin
- Web UI
- REST API navigation

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a PostgreSQL database, for example:

```text
Database: inventory_db
User: postgres
Password: your_password
Host: localhost
Port: 5432
```

Create a `.env` file in the project root:

```env
DB_SECRET=db-secret
DB_NAME=inventory_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Database Dump

```markdown
### PostgreSQL Database Restore

The PostgreSQL custom-format database dump is available at:

```text
database/inventory_db.dump

```bash
sudo -u postgres createdb inventory_db

sudo -u postgres pg_restore \
    -d inventory_db \
    inventory_db.dump
```

After restoring the database, create a superuser if required:

```bash
python manage.py createsuperuser
```

Run the project:

```bash
python manage.py runserver
```

## URLs

Web UI:

```text
http://127.0.0.1:8000/
```

Django Admin:

```text
http://127.0.0.1:8000/admin/
```

REST API:

```text
http://127.0.0.1:8000/api/
```

Demo user:

```text
Username: demo
Password: demo1234
```

## REST APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET/PATCH | `/api/profile/` | User profile |
| GET/POST | `/api/customer-categories/` | Customer categories |
| GET/PUT/PATCH/DELETE | `/api/customer-categories/<id>/` | Category details |
| GET/POST | `/api/customers/` | Customers |
| GET/PUT/PATCH/DELETE | `/api/customers/<id>/` | Customer details |
| GET/POST | `/api/products/` | Products |
| GET/PUT/PATCH/DELETE | `/api/products/<id>/` | Product details |
| GET/POST | `/api/invoices/` | Invoices |
| GET/PUT/PATCH/DELETE | `/api/invoices/<id>/` | Invoice details |
| GET | `/api/reports/invoice-summary/` | Invoice summary |

