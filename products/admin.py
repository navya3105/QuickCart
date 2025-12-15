from django.contrib import admin
from .models import Product, Category, ProductImage, ProductVariant, StockNotification, Review

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'order']


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1
    fields = ['variant_type', 'name', 'price_adjustment', 'stock', 'sku', 'is_active']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'is_active', 'is_featured', 'created_at']
    list_filter = ['category', 'is_active', 'is_featured', 'created_at']
    search_fields = ['name', 'description', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['price', 'stock', 'is_active', 'is_featured']
    inlines = [ProductImageInline, ProductVariantInline]
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'description', 'category')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'stock', 'is_active', 'is_featured')
        }),
        ('Media', {
            'fields': ('image',)
        }),
    )


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'alt_text', 'order', 'created_at']
    list_filter = ['created_at']
    search_fields = ['product__name', 'alt_text']
    ordering = ['product', 'order']


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ['product', 'variant_type', 'name', 'final_price', 'stock', 'is_active']
    list_filter = ['variant_type', 'is_active', 'created_at']
    search_fields = ['product__name', 'name', 'sku']
    list_editable = ['stock', 'is_active']
    ordering = ['product', 'variant_type', 'name']


@admin.register(StockNotification)
class StockNotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'variant', 'email', 'notified', 'created_at']
    list_filter = ['notified', 'created_at']
    search_fields = ['user__username', 'product__name', 'email']
    readonly_fields = ['notified_at']
    ordering = ['-created_at']


