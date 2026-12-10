from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'fagungis-test-only'
DEBUG = False
ALLOWED_HOSTS = ['*']
INSTALLED_APPS = ['django.contrib.staticfiles']
ROOT_URLCONF = 'demo.urls'
WSGI_APPLICATION = 'demo.wsgi.application'
DATABASES = {}
STATIC_URL = '/site_media/static/'
STATIC_ROOT = BASE_DIR / 'site_media' / 'static'
STATICFILES_DIRS = [BASE_DIR / 'assets']
