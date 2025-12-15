from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns = [
     path('', views.products, name='products'),
     path('<slug:slug>/', views.product_detail, name='product_detail'),
     path('<slug:slug>/review/', views.add_review, name='add_review'),
     path('<slug:slug>/notify/', views.request_stock_notification, name='request_stock_notification'),
     path('variant/<int:variant_id>/info/', views.get_variant_info, name='get_variant_info'),
 ]