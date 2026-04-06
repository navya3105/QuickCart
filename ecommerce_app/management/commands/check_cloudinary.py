from django.core.management.base import BaseCommand
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Check Cloudinary configuration and test upload'

    def handle(self, *args, **options):
        self.stdout.write("=" * 60)
        self.stdout.write("CLOUDINARY CONFIGURATION CHECK")
        self.stdout.write("=" * 60)
        
        # Check environment variable
        cloudinary_url = os.getenv('CLOUDINARY_URL')
        self.stdout.write(f"\n1. CLOUDINARY_URL environment variable:")
        if cloudinary_url:
            # Show first 30 chars for security
            self.stdout.write(self.style.SUCCESS(f"   ✓ Set: {cloudinary_url[:30]}..."))
        else:
            self.stdout.write(self.style.ERROR("   ✗ NOT SET"))
            return
        
        # Check Django settings
        self.stdout.write(f"\n2. Django DEFAULT_FILE_STORAGE:")
        storage = getattr(settings, 'DEFAULT_FILE_STORAGE', 'Not set')
        if 'cloudinary' in storage.lower():
            self.stdout.write(self.style.SUCCESS(f"   ✓ {storage}"))
        else:
            self.stdout.write(self.style.ERROR(f"   ✗ {storage}"))
            self.stdout.write(self.style.WARNING("   Images will be stored locally!"))
        
        # Check if cloudinary module is available
        self.stdout.write(f"\n3. Cloudinary Python module:")
        try:
            import cloudinary
            import cloudinary.uploader
            self.stdout.write(self.style.SUCCESS(f"   ✓ Installed (version {cloudinary.VERSION})"))
        except ImportError as e:
            self.stdout.write(self.style.ERROR(f"   ✗ Import error: {e}"))
            return
        
        # Parse Cloudinary config
        self.stdout.write(f"\n4. Cloudinary configuration:")
        try:
            from cloudinary import config as cloudinary_config
            cfg = cloudinary_config()
            self.stdout.write(self.style.SUCCESS(f"   ✓ Cloud name: {cfg.cloud_name}"))
            self.stdout.write(self.style.SUCCESS(f"   ✓ API key: {cfg.api_key}"))
            self.stdout.write(self.style.SUCCESS(f"   ✓ API secret: {'*' * len(cfg.api_secret)}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"   ✗ Error: {e}"))
        
        # Test upload
        self.stdout.write(f"\n5. Test upload:")
        try:
            import cloudinary.uploader
            import io
            from PIL import Image
            
            # Create a small test image
            img = Image.new('RGB', (100, 100), color='red')
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            
            # Upload to Cloudinary
            result = cloudinary.uploader.upload(
                img_io,
                folder='test',
                public_id='diagnostic_test',
                overwrite=True
            )
            
            self.stdout.write(self.style.SUCCESS(f"   ✓ Upload successful!"))
            self.stdout.write(f"   URL: {result.get('secure_url')}")
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"   ✗ Upload failed: {e}"))
        
        # Check media settings
        self.stdout.write(f"\n6. Media settings:")
        self.stdout.write(f"   MEDIA_URL: {settings.MEDIA_URL}")
        self.stdout.write(f"   MEDIA_ROOT: {getattr(settings, 'MEDIA_ROOT', 'Not set')}")
        
        self.stdout.write("\n" + "=" * 60)
        self.stdout.write(self.style.SUCCESS("Diagnostic complete!"))
        self.stdout.write("=" * 60)
