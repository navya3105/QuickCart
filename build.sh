#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

# Create media directories
python create_media_dirs.py

python manage.py collectstatic --no-input --clear
python manage.py migrate

# Create superuser automatically
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
"

# Create sample products
python manage.py create_sample_products