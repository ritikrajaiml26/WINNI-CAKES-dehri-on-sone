"""
WSGI config for winni_project on Local & Vercel.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'winni_project.settings')

application = get_wsgi_application()
app = application
