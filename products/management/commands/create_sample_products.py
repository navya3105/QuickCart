from django.core.management.base import BaseCommand
from products.models import Product, Category
from decimal import Decimal

class Command(BaseCommand):
    help = 'Create sample products for testing'

    def handle(self, *args, **options):
        # Create categories if they don't exist
        electronics, _ = Category.objects.get_or_create(
            name=Category.ELECTRONICS
        )
        
        fashion, _ = Category.objects.get_or_create(
            name=Category.FASHION
        )
        
        books, _ = Category.objects.get_or_create(
            name=Category.BOOKS
        )

        # Sample products (without images initially - can be added via admin)
        sample_products = [
            {
                'name': 'Wireless Headphones',
                'description': 'High-quality wireless headphones with noise cancellation. Perfect for music lovers and professionals who need crystal clear audio quality.',
                'price': Decimal('99.99'),
                'category': electronics,
                'stock': 50,
                'is_featured': True,
            },
            {
                'name': 'Smartphone',
                'description': 'Latest model smartphone with advanced features including high-resolution camera, long battery life, and fast processing.',
                'price': Decimal('699.99'),
                'category': electronics,
                'stock': 25,
                'is_featured': True,
            },
            {
                'name': 'Cotton T-Shirt',
                'description': 'Comfortable 100% cotton t-shirt available in multiple colors and sizes. Perfect for casual wear.',
                'price': Decimal('19.99'),
                'category': fashion,
                'stock': 100,
                'is_featured': False,
            },
            {
                'name': 'Jeans',
                'description': 'Classic blue jeans made from premium denim. Available in various sizes with a comfortable fit.',
                'price': Decimal('49.99'),
                'category': fashion,
                'stock': 75,
                'is_featured': False,
            },
            {
                'name': 'Python Programming Book',
                'description': 'Complete guide to Python programming for beginners and intermediate developers. Includes practical examples and exercises.',
                'price': Decimal('29.99'),
                'category': books,
                'stock': 30,
                'is_featured': True,
            },
        ]

        created_count = 0
        for product_data in sample_products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                created_count += 1
                self.stdout.write(f"Created product: {product.name}")
            else:
                self.stdout.write(f"Product already exists: {product.name}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {created_count} new products. "
                f"Total products in database: {Product.objects.count()}"
            )
        )