"""
WSGI config for dropbox_sign_project project.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dropbox_sign_project.settings")

application = get_wsgi_application()
