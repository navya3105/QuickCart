"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.static import serve
from ecommerce_app.views_setup import create_admin
import os

# Customize admin site
admin.site.site_header = "Ecommerce Admin"
admin.site.site_title = "Ecommerce Admin Portal"
admin.site.index_title = "Welcome to Ecommerce Administration"

# Simple health check view
@csrf_exempt
def health_check(request):
    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"Health check request from {request.META.get('REMOTE_ADDR')}")
    logger.info(f"Host header: {request.META.get('HTTP_HOST')}")
    logger.info(f"X-Forwarded-Proto: {request.META.get('HTTP_X_FORWARDED_PROTO')}")
    
    return JsonResponse({
        'status': 'ok',
        'debug': settings.DEBUG,
        'allowed_hosts': settings.ALLOWED_HOSTS,
        'host_header': request.META.get('HTTP_HOST'),
        'remote_addr': request.META.get('REMOTE_ADDR'),
        'media_storage': getattr(settings, 'DEFAULT_FILE_STORAGE', 'default'),
        'cloudinary_configured': bool(os.getenv('CLOUDINARY_URL')),
    })


urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', health_check, name='health_check'),
    path('setup-admin-user/', create_admin, name='setup_admin'),  # One-time setup URL
    path('',include('ecommerce_app.urls')),
    path('products/',include('products.urls')),
    path('payments/',include('payments.urls')),
    path('cart/',include('cart.urls')),
    path('users/',include('users.urls')),
    path('profile/',include('Profile.urls')),
    path('orders/',include('orders.urls')),
]

# Serve static files
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Serve media files only in development (Cloudinary handles production)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
