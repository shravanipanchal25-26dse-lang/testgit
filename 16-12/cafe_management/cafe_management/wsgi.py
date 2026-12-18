import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cafe_management.settings")
application = get_wsgi_application()

# Ensure SQLite tables exist in /tmp on Vercel startup
if os.environ.get("VERCEL") or not os.path.exists("/var/task/db.sqlite3"):
    from django.core.management import call_command
    call_command("migrate", interactive=False, verbosity=0)

app = application