from .base import *

# Ensure debug is True for local development
DEBUG = True

# Add django-debug-toolbar to development environments
INSTALLED_APPS += [
    'debug_toolbar',
]

MIDDLEWARE = [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
] + MIDDLEWARE

# Django Debug Toolbar requires INTERNAL_IPS
INTERNAL_IPS = [
    '127.0.0.1',
    'localhost',
]

# Email backend for development (outputs emails to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
