from django.shortcuts import render
from django.http import HttpResponse
from products.models import Product, Category
from .models import CarouselImage


def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:4]
    categories = Category.objects.all()
    carousel_images = CarouselImage.objects.filter(is_active=True)[:5]  # Limit to 5 slides
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'carousel_images': carousel_images
    }
    return render(request, 'home.html', context)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def terms(request):
    return render(request, 'terms.html')

def privacy(request):
    return render(request, 'privacy.html')

def help_centre(request):
    return render(request, 'help_centre.html')

def shipping_info(request):
    return render(request, 'shipping_info.html')
    