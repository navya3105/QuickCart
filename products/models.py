from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from django.utils.text import slugify

# Create your models here.



class Category(models.Model):
    ELECTRONICS = 'electronics'
    FASHION = 'fashion'
    HOME_GARDEN = 'home_garden'
    BOOKS = 'books'
    SPORTS = 'sports'
    BEAUTY = 'beauty'
    TOYS = 'toys'
    
    CATEGORY_CHOICES = [
        (ELECTRONICS, 'Electronics'),
        (FASHION, 'Fashion'),
        (HOME_GARDEN, 'Home & Garden'),
        (BOOKS, 'Books'),
        (SPORTS, 'Sports'),
        (BEAUTY, 'Beauty & Health'),
        (TOYS, 'Toys & Games'),
    ]
    
    name = models.CharField(max_length=150, choices=CATEGORY_CHOICES, unique=True)

    def __str__(self):
        return self.get_name_display()
    
    class Meta:
        verbose_name_plural = "Categories"


class Product(models.Model):  
    name = models.CharField(max_length=150)
    description = models.TextField()  
    price = models.DecimalField(max_digits=10, decimal_places=2)  
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)  
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False, help_text='Display this product on the home page')

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']
    
    @property
    def is_in_stock(self):
        """Check if product is in stock"""
        return self.stock > 0
    
    def reduce_stock(self, quantity):
        """Reduce stock when product is purchased"""
        if quantity > self.stock:
            raise ValidationError(f"Only {self.stock} items available in stock")
        self.stock -= quantity
        if self.stock == 0:
            self.is_active = False  # Automatically deactivate when out of stock
        self.save()
    
    def increase_stock(self, quantity):
        """Increase stock (e.g., when order is cancelled)"""
        was_out_of_stock = self.stock == 0
        self.stock += quantity
        if not self.is_active and self.stock > 0:
            self.is_active = True
        self.save()
        
        # Send stock notifications if product was out of stock
        if was_out_of_stock and self.stock > 0:
            from .email_utils import notify_stock_available
            notify_stock_available(self)
    
    def get_average_rating(self):
        """Calculate average rating for this product"""
        reviews = self.reviews.all()
        if reviews:
            return sum(review.rating for review in reviews) / len(reviews)
        return 0
    
    def get_rating_count(self):
        """Get total number of reviews"""
        return self.reviews.count()
    
    def get_all_images(self):
        """Get main image + additional images"""
        images = []
        if self.image:
            images.append(self.image)
        images.extend([img.image for img in self.images.all()])
        return images
    
    def has_variants(self):
        """Check if product has variants"""
        return self.variants.filter(is_active=True).exists()
    
    def get_variant_types(self):
        """Get unique variant types for this product"""
        return self.variants.filter(is_active=True).values_list('variant_type', flat=True).distinct()
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            # Ensure slug is unique
            counter = 1
            original_slug = self.slug
            while Product.objects.filter(slug=self.slug).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        """Get the URL for this product's detail page"""
        from django.urls import reverse
        return reverse('product_detail', kwargs={'slug': self.slug})


class ProductImage(models.Model):
    """Additional images for products beyond the main image"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to="products/gallery/")
    alt_text = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.product.name} - Image {self.order}"
    
    class Meta:
        ordering = ['order', 'id']


class ProductVariant(models.Model):
    """Product variations like size, color, etc."""
    VARIANT_TYPES = [
        ('size', 'Size'),
        ('color', 'Color'),
        ('material', 'Material'),
        ('style', 'Style'),
    ]
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    variant_type = models.CharField(max_length=20, choices=VARIANT_TYPES)
    name = models.CharField(max_length=100)  # e.g., "Large", "Red", "Cotton"
    price_adjustment = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.product.name} - {self.get_variant_type_display()}: {self.name}"
    
    @property
    def final_price(self):
        return self.product.price + self.price_adjustment
    
    @property
    def is_in_stock(self):
        return self.stock > 0
    
    def increase_stock(self, quantity):
        """Increase variant stock and notify if it was out of stock"""
        was_out_of_stock = self.stock == 0
        self.stock += quantity
        if not self.is_active and self.stock > 0:
            self.is_active = True
        self.save()
        
        # Send stock notifications if variant was out of stock
        if was_out_of_stock and self.stock > 0:
            from .email_utils import notify_stock_available
            notify_stock_available(self.product, self)
    
    class Meta:
        unique_together = ('product', 'variant_type', 'name')
        ordering = ['variant_type', 'name']


class StockNotification(models.Model):
    """Email notifications when products come back in stock"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stock_notifications')
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    email = models.EmailField()
    notified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    notified_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.email} - {self.product.name}"
    
    class Meta:
        unique_together = ('user', 'product', 'variant')
        ordering = ['-created_at']


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.user.username} -{self.product.name} ({self.rating}*)"
    class Meta:
        ordering=['-created_at']
        unique_together=('user','product')

