from django.shortcuts import render
from django.http import HttpResponse
from products.models import Product
from cart.models import Cart
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
def cart(request):
    cart_items=Cart.objects.all()
    context={
        'cart_items':cart_items
    }
    return render(request,'cart.html',context)

def checkout(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_items=Cart.objects.filter(user=request.user)
    total_price=0
    for item in cart_items:
        total_price+=item.product.price*item.quantity
    
    # Get user's addresses
    from Profile.models import Address
    addresses = Address.objects.filter(user=request.user)
    default_address = addresses.filter(is_default=True).first()
    
    context={
        'cart_items':cart_items,
        'total_price':total_price,
        'addresses': addresses,
        'default_address': default_address
    }
    return render(request,'checkout.html',context)

def add_to_cart(request, product_id):
    if not request.user.is_authenticated:
        return redirect('login')

    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1)) if request.method == 'POST' else 1
    variant_id = request.POST.get('variant_id') if request.method == 'POST' else None
    
    # Check if product is active
    if not product.is_active:
        messages.error(request, f'{product.name} is currently unavailable')
        return redirect('products')
    
    # Check stock availability (product or variant)
    available_stock = product.stock
    if variant_id:
        from products.models import ProductVariant
        try:
            variant = ProductVariant.objects.get(id=variant_id, product=product)
            if not variant.is_active:
                messages.error(request, f'Selected variant is currently unavailable')
                return redirect('product_detail', slug=product.slug)
            available_stock = variant.stock
        except ProductVariant.DoesNotExist:
            messages.error(request, 'Invalid product variant selected')
            return redirect('product_detail', slug=product.slug)
    
    if available_stock < quantity:
        messages.error(request, f'Only {available_stock} {product.name} available in stock.')
        return redirect('product_detail', slug=product.slug)
    
    # Create cart item
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        # Check if adding quantity exceeds stock
        new_quantity = cart_item.quantity + quantity
        if new_quantity > available_stock:
            messages.error(request, f'Only {available_stock} {product.name} available in stock. You already have {cart_item.quantity} in your cart.')
            return redirect('product_detail', slug=product.slug) if hasattr(product, 'slug') else redirect('products')
        else:
            cart_item.quantity = new_quantity
            cart_item.save()
            messages.success(request, f'{quantity} {product.name} added to cart!')
    else:
        messages.success(request, f'{quantity} {product.name} added to cart!')
    
    return redirect('cart')


def remove_from_cart(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_item = get_object_or_404(Cart, id=item_id, user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.success(request, f'{product_name} removed from cart!')
    return redirect('cart')


def increase_quantity(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_item = get_object_or_404(Cart, id=item_id, user=request.user)
    
    # Check if increasing quantity exceeds available stock
    if cart_item.quantity + 1 > cart_item.product.stock:
        messages.error(request, f'Only {cart_item.product.stock} {cart_item.product.name} available in stock.')
        return redirect('cart')
    
    cart_item.quantity += 1
    cart_item.save()
    messages.success(request, f'Quantity updated for {cart_item.product.name}')
    return redirect('cart')

def decrease_quantity(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_item = get_object_or_404(Cart, id=item_id, user=request.user)
    
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    
    return redirect('cart')