from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('terms/',views.terms,name='terms'),
    path('privacy/',views.privacy,name='privacy'),
    path('help/',views.help_centre,name='help_centre'),
    path('shipping/',views.shipping_info,name='shipping_info'),
]