from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from .models import Product, Category, ProductVariant, StockNotification, Review
from cart.models import Cart


def products(request):
    # Start with all active products
    products = Product.objects.filter(is_active=True).select_related('category')
    categories = Category.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Category filter
    selected_categories = request.GET.getlist('category')
    if selected_categories:
        products = products.filter(category__name__in=selected_categories)
    
    # Price range filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Sorting
    sort_by = request.GET.get('sort', '-created_at')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'name':
        products = products.order_by('name')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('-created_at')
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_categories': selected_categories,
        'min_price': min_price or 0,
        'max_price': max_price or 1000,
    }
    return render(request, 'products.html', context)


def product_detail(request, slug):
    """Product detail page with images, variants, and reviews"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    
    # Get product variants grouped by type
    variant_types = {}
    for variant in product.variants.filter(is_active=True):
        if variant.variant_type not in variant_types:
            variant_types[variant.variant_type] = []
        variant_types[variant.variant_type].append(variant)
    
    # Get reviews with pagination
    reviews = product.reviews.select_related('user').order_by('-created_at')[:10]
    
    # Check if user has already reviewed
    user_has_reviewed = False
    if request.user.is_authenticated:
        user_has_reviewed = product.reviews.filter(user=request.user).exists()
    
    # Get related products (same category)
    related_products = Product.objects.filter(
        category=product.category, 
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'variant_types': variant_types,
        'reviews': reviews,
        'user_has_reviewed': user_has_reviewed,
        'related_products': related_products,
        'average_rating': product.get_average_rating(),
        'rating_count': product.get_rating_count(),
    }
    return render(request, 'product_detail.html', context)


@login_required
def add_review(request, slug):
    """Add a review for a product"""
    if request.method == 'POST':
        product = get_object_or_404(Product, slug=slug)
        
        # Check if user already reviewed this product
        if Review.objects.filter(user=request.user, product=product).exists():
            messages.error(request, 'You have already reviewed this product.')
            return redirect('product_detail', slug=slug)
        
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '')
        
        if rating and 1 <= int(rating) <= 5:
            Review.objects.create(
                user=request.user,
                product=product,
                rating=int(rating),
                comment=comment
            )
            messages.success(request, 'Your review has been added!')
        else:
            messages.error(request, 'Invalid rating. Please select a rating between 1-5 stars.')
    
    return redirect('product_detail', slug=slug)


@login_required
def request_stock_notification(request, slug):
    """Request email notification when product comes back in stock"""
    if request.method == 'POST':
        product = get_object_or_404(Product, slug=slug)
        variant_id = request.POST.get('variant_id')
        
        variant = None
        if variant_id:
            variant = get_object_or_404(ProductVariant, id=variant_id, product=product)
        
        # Check if notification already exists
        notification_exists = StockNotification.objects.filter(
            user=request.user,
            product=product,
            variant=variant,
            notified=False
        ).exists()
        
        if not notification_exists:
            StockNotification.objects.create(
                user=request.user,
                product=product,
                variant=variant,
                email=request.user.email
            )
            messages.success(request, 'You will be notified when this item is back in stock!')
        else:
            messages.info(request, 'You are already subscribed for stock notifications.')
    
    return redirect('product_detail', slug=slug)


def get_variant_info(request, variant_id):
    """AJAX endpoint to get variant information"""
    variant = get_object_or_404(ProductVariant, id=variant_id)
    data = {
        'price': str(variant.final_price),
        'stock': variant.stock,
        'in_stock': variant.is_in_stock,
        'sku': variant.sku
    }
    return JsonResponse(data)


