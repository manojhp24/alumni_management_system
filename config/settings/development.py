from .base import *

# Ensure debug is True for local development
DEBUG = True

# Email backend for development (outputs emails to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
