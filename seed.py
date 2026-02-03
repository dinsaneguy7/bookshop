import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore_project.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Book

def seed():
    # Create Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Superuser 'admin' created (pass: admin123)")

    # Create Normal User
    if not User.objects.filter(username='customer').exists():
        User.objects.create_user('customer', 'customer@example.com', 'customer123')
        print("User 'customer' created (pass: customer123)")

    # Create Initial Books
    books_data = [
        {
            'title': 'Django for Beginners',
            'author': 'William S. Vincent',
            'price': 39.99,
            'stock': 10,
            'description': 'A hands-on guide to building web applications with Django.',
        },
        {
            'title': 'Fluent Python',
            'author': 'Luciano Ramalho',
            'price': 59.99,
            'stock': 5,
            'description': 'Clear, concise, and effective programming with Python.',
        },
        {
            'title': 'Out of Stock Book',
            'author': 'Anonymous',
            'price': 19.99,
            'stock': 0,
            'description': 'This book is currently unavailable.',
        }
    ]

    for data in books_data:
        if not Book.objects.filter(title=data['title']).exists():
            Book.objects.create(**data)
            print(f"Book '{data['title']}' created.")

if __name__ == '__main__':
    seed()
