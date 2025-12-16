from django.db import models

# Create your models here.

class CarouselImage(models.Model):
    """Model for managing carousel images on home page"""
    title = models.CharField(max_length=200,blank=True, help_text="Title text for the carousel slide,")
    subtitle = models.CharField(max_length=300, blank=True, help_text="Optional subtitle text")
    image = models.ImageField(upload_to="carousel/", help_text="Recommended size: 1200x500px")
    link_url = models.URLField(blank=True, help_text="Optional link when image is clicked")
    button_text = models.CharField(max_length=50, blank=True,default="Shop Now", help_text="Text for the button")
    order = models.PositiveIntegerField(default=0, help_text="Order of appearance (lower numbers appear first)")
    is_active = models.BooleanField(default=True, help_text="Show this image in carousel")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Carousel Image"
        verbose_name_plural = "Carousel Images"
    
    def __str__(self):
        return f"{self.title} (Order: {self.order})"
