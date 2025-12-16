import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("SECRET_KEY", "temp-key")
DEBUG = False
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "rest_framework",
    "corsheaders",
    "redeem",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "backend.urls"
WSGI_APPLICATION = "backend.wsgi.application"

DATABASES = {
    "default": {"ENGINE": "django.db.backends.sqlite3"}
}

STATIC_URL = "/static/"
CORS_ALLOW_ALL_ORIGINS = True

REWARBLE_API_TOKEN = os.environ.get("REWARBLE_API_TOKEN")
TELEGRAM_LINK = os.environ.get("TELEGRAM_LINK")
