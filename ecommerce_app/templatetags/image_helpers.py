import os
from django import template
from django.conf import settings

register = template.Library()

@register.filter
def image_exists(image_field):
    """Check if image file actually exists"""
    if image_field and hasattr(image_field, 'path'):
        return os.path.exists(image_field.path)
    return False

@register.filter
def safe_image_url(image_field, fallback_text="No Image"):
    """Return image URL if exists, otherwise return placeholder"""
    if image_field and hasattr(image_field, 'url'):
        # Check if file exists
        if hasattr(image_field, 'path') and os.path.exists(image_field.path):
            return image_field.url
        else:
            # Return placeholder URL
            return f"https://via.placeholder.com/300x300?text={fallback_text.replace(' ', '+')}"
    return f"https://via.placeholder.com/300x300?text={fallback_text.replace(' ', '+')}"