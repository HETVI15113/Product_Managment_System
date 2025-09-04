from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, Sum, Count, F
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Category, Supplier, StockMovement
from .forms import ProductForm, CategoryForm, SupplierForm, StockMovementForm

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    total_suppliers = Supplier.objects.count()
    low_stock_products = Product.objects.filter(quantity_in_stock__lte=F('minimum_stock_level')).count()
    
    recent_products = Product.objects.order_by('-created_at')[:5]
    low_stock_items = Product.objects.filter(quantity_in_stock__lte=F('minimum_stock_level'))[:5]
    # Filter out specific categories from dashboard (replace with actual category names to remove)
    excluded_categories = ["Category1", "Category2"]  # Replace with actual category names
    category_data = Category.objects.annotate(product_count=Count('products')).exclude(
        name__in=excluded_categories
    ).values('name', 'product_count')
    
    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'total_suppliers': total_suppliers,
        'low_stock_products': low_stock_products,
        'recent_products': recent_products,
        'low_stock_items': low_stock_items,
        'category_data': list(category_data),
    }
    return render(request, 'products/dashboard.html', context)

@login_required
def product_list(request):
    products = Product.objects.select_related('category', 'supplier').order_by('-created_at')
    
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(sku__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    category_filter = request.GET.get('category')
    if category_filter:
        products = products.filter(category_id=category_filter)
    
    status_filter = request.GET.get('status')
    if status_filter:
        products = products.filter(status=status_filter)
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
        'status_filter': status_filter,
    }
    return render(request, 'products/product_list.html', context)

@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    stock_movements = product.stock_movements.order_by('-created_at')[:10]
    return render(request, 'products/product_detail.html', {
        'product': product,
        'stock_movements': stock_movements
    })

@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()
            messages.success(request, 'Product created successfully!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Add Product'})

@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Edit Product', 'product': product})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')
    return render(request, 'products/product_confirm_delete.html', {'product': product})

@login_required
def category_list(request):
    categories = Category.objects.annotate(product_count=Count('products')).order_by('name')
    return render(request, 'products/category_list.html', {'categories': categories})

@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'products/category_form.html', {'form': form, 'title': 'Add Category'})

@login_required
def supplier_list(request):
    suppliers = Supplier.objects.annotate(product_count=Count('products')).order_by('name')
    return render(request, 'products/supplier_list.html', {'suppliers': suppliers})

@login_required
def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier created successfully!')
            return redirect('supplier_list')
    else:
        form = SupplierForm()
    return render(request, 'products/supplier_form.html', {'form': form, 'title': 'Add Supplier'})

@login_required
def stock_movement_create(request):
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save(commit=False)
            movement.created_by = request.user
            movement.save()
            
            product = movement.product
            if movement.movement_type == 'in':
                product.quantity_in_stock += movement.quantity
            elif movement.movement_type == 'out':
                product.quantity_in_stock -= movement.quantity
            elif movement.movement_type == 'adjustment':
                product.quantity_in_stock = movement.quantity
            
            product.save()
            messages.success(request, 'Stock movement recorded successfully!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = StockMovementForm()
    return render(request, 'products/stock_movement_form.html', {'form': form})

@login_required
def api_dashboard_data(request):
    # Filter out specific categories from dashboard (replace with actual category names to remove)
    excluded_categories = ["Category1", "Category2"]  # Replace with actual category names
    category_data = list(Category.objects.annotate(
        product_count=Count('products')
    ).exclude(
        name__in=excluded_categories
    ).values('name', 'product_count'))
    
    return JsonResponse({
        'category_data': category_data,
    })
