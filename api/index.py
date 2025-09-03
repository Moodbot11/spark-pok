# api/index.py
import os
from django.core.wsgi import get_wsgi_application

# Point this at your existing Django settings module
# (change "primeapi.settings" if your module name differs)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "primeapi.settings")

app = get_wsgi_application()
