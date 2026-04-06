from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.urls import reverse
from .models import Order, OrderItem
from cart.models import Cart
from products.models import Product
from Profile.models import Address
import uuid
from datetime import datetime

@login_required
def place_order(request):
    print(f"Request method: {request.method}")  # Debug
    print(f"User: {request.user}")  # Debug
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Get user's cart items
                cart_items = Cart.objects.filter(user=request.user)
                if not cart_items.exists():
                    messages.error(request, 'Your cart is empty')
                    return redirect('cart')
                
                # Calculate total and validate stock
                total_amount = 0
                for item in cart_items:
                    # Check if product is active
                    if not item.product.is_active:
                        messages.error(request, f'{item.product.name} is currently unavailable. Please remove it from your cart.')
                        return redirect('cart')
                    
                    # Check if requested quantity exceeds available stock
                    if item.quantity > item.product.stock:
                        messages.error(request, f'Only {item.product.stock} {item.product.name} available in stock. You have {item.quantity} in your cart. Please update your cart.')
                        return redirect('cart')
                    
                    total_amount += item.product.price * item.quantity
                
                # Get address from form or use default address
                address_id = request.POST.get('address_id')
                try:
                    if address_id:
                        address = Address.objects.get(id=address_id, user=request.user)
                    else:
                        address = Address.objects.get(user=request.user, is_default=True)
                    
                    shipping_address = f"{address.full_name}\n{address.address_line1}\n"
                    if address.address_line2:
                        shipping_address += f"{address.address_line2}\n"
                    shipping_address += f"{address.city}, {address.state} {address.postal_code}\n{address.country}"
                except Address.DoesNotExist:
                    messages.error(request, 'Please add an address before placing an order')
                    return redirect('add_address')
                
                # Generate unique order number (format: ORD-YYYYMMDD-XXXXX)
                order_number = f"ORD-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:6].upper()}"
                
                # Create order
                order = Order.objects.create(
                    user=request.user,
                    order_number=order_number,
                    total_amount=total_amount,
                    shipping_address=shipping_address,
                    status='pending'
                )
                
                # Create order items and reduce stock
                for cart_item in cart_items:
                    OrderItem.objects.create(
                        order=order,
                        product=cart_item.product,
                        quantity=cart_item.quantity,
                        price=cart_item.product.price
                    )
                    
                    # Reduce product stock
                    cart_item.product.reduce_stock(cart_item.quantity)
                
                # Clear cart
                cart_items.delete()
                
                messages.success(request, f'Order {order_number} placed successfully!')
                return redirect('order_confirmation', order_id=order.id)
                
        except Exception as e:
            print(f"Order creation error: {str(e)}")  # Debug print
            messages.error(request, f'There was an error processing your order: {str(e)}')
            return redirect('checkout')
    
    return redirect('checkout')

@login_required
def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'order': order
    }
    return render(request, 'orders/order_confirmation.html', context)

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'orders': orders
    }
    return render(request, 'orders/order_history.html', context)

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'order': order
    }
    return render(request, 'orders/order_detail.html', context)
