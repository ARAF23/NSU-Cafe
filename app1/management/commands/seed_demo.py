from decimal import Decimal
from django.core.management.base import BaseCommand
from django.db import transaction
from app1.models import Product, Category, Vendor

class Command(BaseCommand):
    help = 'Populate a new demo database with synthetic menu items.'

    @transaction.atomic
    def handle(self, *args, **options):
        categories = {}
        for name, image in [('Breakfast', 'breakfast.png'), ('Drinks', 'drinks.png'), ('Lunch', 'lunch.png')]:
            categories[name], _ = Category.objects.get_or_create(title=name, defaults={'image': 'demo/' + image})
        vendor, _ = Vendor.objects.get_or_create(title='Demo Cafe', defaults={'image': 'demo/cafe.jpg', 'description': 'Sample cafeteria vendor.', 'address': 'Demo campus', 'contact': 'Not available'})
        for title, category, image, price in [('Paratha', 'Breakfast', 'paratha.jpg', '30'), ('Pancake', 'Breakfast', 'pancake.jpg', '60'), ('Orange Soda', 'Drinks', 'fanta.png', '40'), ('Cola', 'Drinks', 'pepsi.jpg', '40'), ('Fruit Juice', 'Drinks', 'juice.png', '50'), ('Samosa', 'Lunch', 'samosa.jpg', '25')]:
            product, _ = Product.objects.get_or_create(title=title, vendor=vendor, defaults={'category': categories[category], 'image': 'demo/' + image, 'description': 'Sample menu item for the portfolio demo.', 'price': Decimal(price), 'old_price': Decimal(price) + 10, 'product_status': 'published', 'featured': True, 'in_stock': True})
            product.tags.add(category.lower())
        self.stdout.write(self.style.SUCCESS('Synthetic demo catalog ready.'))
