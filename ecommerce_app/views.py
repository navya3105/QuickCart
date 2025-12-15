from django.shortcuts import render
from django.http import HttpResponse
from products.models import Product, Category


def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:4]
    categories = Category.objects.all()
    context = {
        'featured_products': featured_products,
        'categories': categories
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
    