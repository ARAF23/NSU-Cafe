from django.http import JsonResponse
from django.shortcuts import render
from django.conf import settings
from django.views.static import serve


class DemoGuard:

    ALLOWED = {
        'index', 'HomePage', 'popular', 'items',
        'categorylist', 'category_product_list_view',
        'vendor_list_view', 'vendor_detail_view',
        'product_detail_view', 'tag_list',
        'filter_product', 'search_view',
        'cart_view', 'add_to_cart',
        'delete_item_from_cart', 'update_cart',
        'demo_checkout',
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_view(
        self, request, view_func, view_args, view_kwargs
    ):

        # Allow local static and demo media files
        if settings.DEBUG and request.method in ('GET', 'HEAD'):
            if view_func is serve:
                if request.path.startswith(
                    (settings.STATIC_URL, settings.MEDIA_URL)
                ):
                    return None

        # Allow approved demo features
        if (
            request.method in ('GET', 'HEAD')
            and view_func.__module__ == 'app1.views'
            and view_func.__name__ in self.ALLOWED
        ):
            return None

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse(
                {'error': 'This feature is disabled in the public demo.'},
                status=403
            )

        return render(request, 'demo_notice.html', status=403)
