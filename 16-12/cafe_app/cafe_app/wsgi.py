import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cafe_app.settings")
application = get_wsgi_application()

# Auto-run migrations in /tmp when running on Vercel
if os.environ.get("VERCEL"):
    from django.core.management import call_command
    call_command("migrate", interactive=False, verbosity=0)

app = application
