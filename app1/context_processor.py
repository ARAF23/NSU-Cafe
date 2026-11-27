from app1.models import Product, Vendor, Category
from taggit.models import Tag
from django.db.models import Min, Max


def default(request):
    products = Product.objects.filter(product_status='published')
    return {'categories': Category.objects.all(), 'vendors': Vendor.objects.all(), 'products': products, 'all_tags': Tag.objects.all(), 'wishlist': [], 'address': None, 'min_max_price': products.aggregate(Min('price'), Max('price'))}
