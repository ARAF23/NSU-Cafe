# NSU Cafe: portfolio-only deployment

This snapshot is for a fresh database only. It preserves the catalog and cart UI and uses synthetic menu items. Account, admin, payment, review, wishlist and address endpoints are blocked by a server-side allowlist. Checkout is an illustrative summary; it never creates an order. Original functionality is retained in source where possible but intentionally unreachable in this demo. Do not remove the guard to run a real shop.

## Local smoke test (Python 3.11+)

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Set DJANGO_SECRET_KEY to a newly generated value and DJANGO_DEBUG=True in your local shell. Generate a key with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`. Never commit it. Then run:

```bash
python manage.py check
python manage.py migrate
python manage.py seed_demo
python manage.py collectstatic --noinput
python manage.py runserver
```

Visit http://127.0.0.1:8000/items/. Test browsing, cart, checkout and verify /admin/ and /signup/ are blocked.

## Hosted WSGI (e.g. PythonAnywhere)

Use Python 3.11+ with a virtualenv, install requirements, set DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS to your exact hostname, DJANGO_CSRF_TRUSTED_ORIGINS to your HTTPS origin, and DJANGO_DEBUG=False. Run check, migrate, seed_demo and collectstatic. Configure the WSGI project module `cafeteria.wsgi`, virtualenv, and static mappings `/static/` -> project/staticfiles and `/media/` -> project/media. Use HTTPS. Never upload the old database. Keep the new SQLite database private.

## Before publishing

Revoke exposed Gmail app password, rotate Django secret key, purge old database and credentials from Git history, and review rights/privacy for retained static and food imagery. Dependencies could not be installed in the preparation environment; deployment and functionality are not yet verified. Historical migrations were adjusted for fresh demo only (decimal precision and placeholder ID); do not apply to an existing database. CKEditor is a legacy dependency and uploads are blocked. Cart mutations retain original GET-based AJAX for this session-only demo; a real shop requires a POST/CSRF redesign.

## Visual theme

The shared storefront theme is in `static/css/cafe-theme.css`. It is loaded after the original stylesheets. The original homepage photography and dark overlays are retained, the loading screen uses black with an orange spinner, and catalog pages use white surfaces with burnt-orange accents. Run `collectstatic` again after updating CSS on a hosted site. Theme components were smoke-tested in Chromium independently of Django; full routed-page testing still requires the installed project.
