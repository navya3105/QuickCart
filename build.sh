#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

# Create media directories
python create_media_dirs.py

python manage.py collectstatic --no-input --clear

# Run migrations first
echo "Running database migrations..."
python manage.py migrate

# Create superuser - with better error handling
echo "Creating admin superuser..."
python manage.py create_admin

# Check Cloudinary configuration
echo "Checking Cloudinary configuration..."
python manage.py check_cloudinary

# Create sample products
echo "Creating sample products..."
python manage.py create_sample_products || echo "⚠️  Sample products creation skipped"