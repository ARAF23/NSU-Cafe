"""Run from the project root with the active virtual environment."""
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','cafeteria.settings')
os.environ.setdefault('DJANGO_DEBUG','True')
from django.core.management.utils import get_random_secret_key
os.environ.setdefault('DJANGO_SECRET_KEY',get_random_secret_key())
import django
django.setup()
from django.test import Client
from app1.models import Product, CartOrder
from decimal import Decimal
from django.conf import settings
c=Client(HTTP_HOST='localhost',raise_request_exception=False)
failed=[]
def check(label, fn):
    try:
        assert fn(), 'unexpected response'
        print('PASS:',label)
    except Exception as e:
        failed.append(label)
        print('FAIL:',label, str(e))
def status(url, expected=200, **kwargs):
    r=c.get(url, **kwargs)
    return r.status_code==expected
p=Product.objects.filter(product_status='published',in_stock=True).first()
if p is None:
    raise SystemExit('Run python manage.py seed_demo first.')
for label,url in [('Homepage','/'),('Menu','/items/'),('Product detail','/item/'+p.pid),('Categories','/category/'),('Vendors','/vendors/'),('Search','/search/?q='+p.title),('Price filter','/filter-products/?min_price=0&max_price=1000'),('Product image',p.image.url)]:
    check(label,lambda url=url:status(url))
for url in ['/admin/','/signup/','/login/','/dashboard/','/wishlist/','/payment-completed/']:
    check('Blocked '+url,lambda url=url:status(url,403))
orders=CartOrder.objects.count()
def add():
    r=c.get('/add-to-cart/',{'id':p.pk,'qty':2,'price':'0.01'})
    return r.status_code==200 and Decimal(r.json()['data'][str(p.pk)]['price'])==p.price
check('Add to cart; ignores browser price',add)
check('Cart page',lambda:status('/cart/'))
check('Update quantity',lambda:status('/update-cart/',data={'id':p.pk,'qty':3}) and c.session['cart_data_obj'][str(p.pk)]['qty']==3)
check('Reject invalid quantity',lambda:status('/update-cart/',400,data={'id':p.pk,'qty':-1}))
check('Simulated checkout',lambda:status('/checkout/') and CartOrder.objects.count()==orders)
check('Remove item',lambda:status('/delete-from-cart/',data={'id':p.pk}) and not c.session.get('cart_data_obj'))
print('\nFailed:',len(failed),'; '.join(failed))
