#!/usr/bin/env python
"""
Database setup script for Product Management System
Run this script to create the database tables and add sample data
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'product_management.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Category, Supplier, Product, StockMovement

def create_sample_data():
    """Create sample data for the Product Management System"""
    
    print("Creating sample data...")
    
    # Create superuser if it doesn't exist
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("✓ Created admin user (username: admin, password: admin123)")
    
    # Create sample user
    if not User.objects.filter(username='manager').exists():
        user = User.objects.create_user('manager', 'manager@example.com', 'manager123')
        print("✓ Created manager user (username: manager, password: manager123)")
    else:
        user = User.objects.get(username='manager')
    
    # Create categories
    categories_data = [
        {'name': 'Electronics', 'description': 'Electronic devices and accessories'},
        {'name': 'Clothing', 'description': 'Apparel and fashion items'},
        {'name': 'Books', 'description': 'Books and educational materials'},
        {'name': 'Home & Garden', 'description': 'Home improvement and garden supplies'},
        {'name': 'Sports', 'description': 'Sports equipment and accessories'},
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        categories.append(category)
        if created:
            print(f"✓ Created category: {category.name}")
    
    # Create suppliers
    suppliers_data = [
        {
            'name': 'TechCorp Solutions',
            'email': 'contact@techcorp.com',
            'phone': '+1-555-0101',
            'address': '123 Tech Street, Silicon Valley, CA 94000'
        },
        {
            'name': 'Fashion Forward Inc.',
            'email': 'orders@fashionforward.com',
            'phone': '+1-555-0202',
            'address': '456 Fashion Ave, New York, NY 10001'
        },
        {
            'name': 'BookWorld Distributors',
            'email': 'sales@bookworld.com',
            'phone': '+1-555-0303',
            'address': '789 Library Lane, Boston, MA 02101'
        },
        {
            'name': 'HomeStyle Suppliers',
            'email': 'info@homestyle.com',
            'phone': '+1-555-0404',
            'address': '321 Home Blvd, Chicago, IL 60601'
        },
        {
            'name': 'SportZone Wholesale',
            'email': 'wholesale@sportzone.com',
            'phone': '+1-555-0505',
            'address': '654 Athletic Way, Denver, CO 80201'
        },
    ]
    
    suppliers = []
    for sup_data in suppliers_data:
        supplier, created = Supplier.objects.get_or_create(
            name=sup_data['name'],
            defaults=sup_data
        )
        suppliers.append(supplier)
        if created:
            print(f"✓ Created supplier: {supplier.name}")
    
    # Create sample products
    products_data = [
        {
            'name': 'Wireless Bluetooth Headphones',
            'description': 'High-quality wireless headphones with noise cancellation',
            'category': categories[0],  # Electronics
            'supplier': suppliers[0],   # TechCorp
            'sku': 'TECH-WBH-001',
            'price': 199.99,
            'cost_price': 120.00,
            'quantity_in_stock': 50,
            'minimum_stock_level': 10,
            'status': 'active'
        },
        {
            'name': 'Smartphone Case',
            'description': 'Protective case for latest smartphone models',
            'category': categories[0],  # Electronics
            'supplier': suppliers[0],   # TechCorp
            'sku': 'TECH-SPC-002',
            'price': 29.99,
            'cost_price': 15.00,
            'quantity_in_stock': 5,     # Low stock
            'minimum_stock_level': 20,
            'status': 'active'
        },
        {
            'name': 'Cotton T-Shirt',
            'description': '100% cotton comfortable t-shirt in various colors',
            'category': categories[1],  # Clothing
            'supplier': suppliers[1],   # Fashion Forward
            'sku': 'FASH-CTS-003',
            'price': 24.99,
            'cost_price': 12.00,
            'quantity_in_stock': 100,
            'minimum_stock_level': 25,
            'status': 'active'
        },
        {
            'name': 'Python Programming Guide',
            'description': 'Comprehensive guide to Python programming for beginners',
            'category': categories[2],  # Books
            'supplier': suppliers[2],   # BookWorld
            'sku': 'BOOK-PPG-005',
            'price': 49.99,
            'cost_price': 25.00,
            'quantity_in_stock': 8,     # Low stock
            'minimum_stock_level': 10,
            'status': 'active'
        },
    ]
    
    products = []
    for prod_data in products_data:
        product, created = Product.objects.get_or_create(
            sku=prod_data['sku'],
            defaults={**prod_data, 'created_by': user}
        )
        products.append(product)
        if created:
            print(f"✓ Created product: {product.name}")
    
    print("\n🎉 Sample data created successfully!")
    print("\nYou can now login with:")
    print("Admin: username=admin, password=admin123")
    print("Manager: username=manager, password=manager123")

if __name__ == '__main__':
    create_sample_data()
