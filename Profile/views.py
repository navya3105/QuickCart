from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import UserProfile
from .models import Address

@login_required
def Profile(request):
    # Get or create user profile
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # Get user's recent orders
    try:
        from orders.models import Order
        recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:3]
        total_orders_count = Order.objects.filter(user=request.user).count()
    except:
        recent_orders = []
        total_orders_count = 0
    
    context = {
        'recent_orders': recent_orders,
        'total_orders_count': total_orders_count
    }
    return render(request, 'Profile/profile.html', context)

@login_required
def edit_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Update user info
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        # Update profile
        profile.phone = request.POST.get('phone', '')
        
        # Handle profile picture upload
        if request.FILES.get('profile_picture'):
            profile.profile_picture = request.FILES['profile_picture']
        
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    return render(request, 'Profile/edit_profile.html')

@login_required
def add_address(request):
    if request.method == 'POST':
        # Create new address
        address = Address(
            user=request.user,
            full_name=request.POST.get('full_name'),
            phone_number=request.POST.get('phone_number'),
            address_line1=request.POST.get('address_line1'),
            address_line2=request.POST.get('address_line2', ''),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            postal_code=request.POST.get('postal_code'),
            country=request.POST.get('country', 'USA'),
            address_type=request.POST.get('address_type', 'shipping'),
            is_default=request.POST.get('is_default') == 'on'
        )
        
        # If this is set as default, unset other default addresses
        if address.is_default:
            Address.objects.filter(user=request.user, is_default=True).update(is_default=False)
        
        address.save()
        messages.success(request, 'Address added successfully!')
        return redirect('profile')
    
    return render(request, 'Profile/add_address.html')

@login_required
def edit_address(request, address_id):
    address = Address.objects.get(id=address_id, user=request.user)
    
    if request.method == 'POST':
        address.full_name = request.POST.get('full_name')
        address.phone_number = request.POST.get('phone_number')
        address.address_line1 = request.POST.get('address_line1')
        address.address_line2 = request.POST.get('address_line2', '')
        address.city = request.POST.get('city')
        address.state = request.POST.get('state')
        address.postal_code = request.POST.get('postal_code')
        address.country = request.POST.get('country', 'USA')
        address.address_type = request.POST.get('address_type', 'shipping')
        address.is_default = request.POST.get('is_default') == 'on'
        
        # If this is set as default, unset other default addresses
        if address.is_default:
            Address.objects.filter(user=request.user, is_default=True).exclude(id=address_id).update(is_default=False)
        
        address.save()
        messages.success(request, 'Address updated successfully!')
        return redirect('profile')
    
    return render(request, 'Profile/edit_address.html', {'address': address})

@login_required
def delete_address(request, address_id):
    address = Address.objects.get(id=address_id, user=request.user)
    address.delete()
    messages.success(request, 'Address deleted successfully!')
    return redirect('profile')
