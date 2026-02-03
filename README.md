# Bookstore Web Application

A modular Django-based bookstore with a custom admin dashboard and customer-facing interface.

## Tech Stack
- Backend: Django
- Frontend: Bootstrap 5
- Database: SQLite

## Key Features
- **Customer UI**: Register, login, browse books, manage cart, place orders.
- **Admin Dashboard**: Manage books (CRUD) and orders (Approve/Reject/Complete).
- **Stock Management**: Stock is reduced only upon admin approval.
- **Modular Architecture**: Separate apps for accounts, products, cart, orders, and dashboard.

## Setup Instructions
1. Ensure the virtual environment is activated.
2. The database has been initialized and seeded.
3. Run the development server:
   ```bash
   python manage.py runserver
   ```
4. Access the site:
   - **Frontend**: `http://127.0.0.1:8000/`
   - **Admin Dashboard**: `http://127.0.0.1:8000/dashboard/` (login as `admin`)

## Created Users
- **Admin**: `admin` / `admin123`
- **Customer**: `customer` / `customer123`
