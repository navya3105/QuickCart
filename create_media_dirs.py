import os
from django.conf import settings

def create_placeholder_images():
    """Create placeholder images if they don't exist"""
    media_dirs = [
        'media/products',
        'media/profiles', 
        'media/carousel'
    ]
    
    for directory in media_dirs:
        full_path = os.path.join(settings.BASE_DIR, directory)
        if not os.path.exists(full_path):
            os.makedirs(full_path, exist_ok=True)
            print(f"Created directory: {full_path}")

if __name__ == "__main__":
    create_placeholder_images()