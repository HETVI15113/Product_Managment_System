#!/usr/bin/env python
"""
Complete setup script for Product Management System
This script handles everything: migrations, database setup, and sample data
"""

import os
import sys
import django
import subprocess

def run_command(command):
    """Run a command and print the result"""
    print(f"Running: {command}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ Success: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {e.stderr}")
        return False

def setup_django():
    """Setup Django environment"""
    # Add the project directory to Python path
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.append(project_dir)
    
    # Setup Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'product_management.settings')
    django.setup()

def create_sample_data():
    """Create sample data for the Product Management System"""
    from django.contrib.auth.models import User
    from products.models import Category, Supplier, Product, StockMovement
    
    print("\n📊 Creating sample data...")
    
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
            'name': 'Denim Jeans',
            'description': 'Classic blue denim jeans with modern fit',
            'category': categories[1],  # Clothing
            'supplier': suppliers[1],   # Fashion Forward
            'sku': 'FASH-DJ-004',
            'price': 79.99,
            'cost_price': 40.00,
            'quantity_in_stock': 30,
            'minimum_stock_level': 15,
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
        {
            'name': 'Garden Hose',
            'description': '50ft expandable garden hose with spray nozzle',
            'category': categories[3],  # Home & Garden
            'supplier': suppliers[3],   # HomeStyle
            'sku': 'HOME-GH-006',
            'price': 39.99,
            'cost_price': 20.00,
            'quantity_in_stock': 25,
            'minimum_stock_level': 5,
            'status': 'active'
        },
        {
            'name': 'Basketball',
            'description': 'Official size basketball for indoor and outdoor play',
            'category': categories[4],  # Sports
            'supplier': suppliers[4],   # SportZone
            'sku': 'SPORT-BB-007',
            'price': 34.99,
            'cost_price': 18.00,
            'quantity_in_stock': 15,
            'minimum_stock_level': 8,
            'status': 'active'
        },
        {
            'name': 'Yoga Mat',
            'description': 'Non-slip yoga mat with carrying strap',
            'category': categories[4],  # Sports
            'supplier': suppliers[4],   # SportZone
            'sku': 'SPORT-YM-008',
            'price': 29.99,
            'cost_price': 15.00,
            'quantity_in_stock': 3,     # Low stock
            'minimum_stock_level': 12,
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
    
    # Create some stock movements
    stock_movements_data = [
        {
            'product': products[0],
            'movement_type': 'in',
            'quantity': 50,
            'reason': 'Initial stock',
        },
        {
            'product': products[1],
            'movement_type': 'out',
            'quantity': 15,
            'reason': 'Sales',
        },
        {
            'product': products[2],
            'movement_type': 'in',
            'quantity': 100,
            'reason': 'New shipment',
        },
    ]
    
    for movement_data in stock_movements_data:
        movement, created = StockMovement.objects.get_or_create(
            product=movement_data['product'],
            movement_type=movement_data['movement_type'],
            quantity=movement_data['quantity'],
            defaults={**movement_data, 'created_by': user}
        )
        if created:
            print(f"✓ Created stock movement for: {movement.product.name}")

def main():
    """Main setup function"""
    print("🚀 Starting Complete Django Product Management Setup...")
    print("=" * 60)
    
    # Step 1: Create migrations
    print("\n📝 Step 1: Creating migrations...")
    if not run_command("python manage.py makemigrations"):
        print("❌ Failed to create migrations")
        return
    
    # Step 2: Apply migrations
    print("\n🗄️ Step 2: Applying migrations...")
    if not run_command("python manage.py migrate"):
        print("❌ Failed to apply migrations")
        return
    
    # Step 3: Setup Django and create sample data
    print("\n⚙️ Step 3: Setting up Django environment...")
    try:
        setup_django()
        create_sample_data()
    except Exception as e:
        print(f"❌ Error setting up sample data: {e}")
        return
    
    print("\n" + "=" * 60)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run: python manage.py runserver")
    print("2. Open: http://127.0.0.1:8000")
    print("3. Login with:")
    print("   - Admin: username=admin, password=admin123")
    print("   - Manager: username=manager, password=manager123")
    print("\n🚀 Happy coding!")

if __name__ == '__main__':
    main()
