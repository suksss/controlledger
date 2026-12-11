import os

from decouple import config

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "django-insecure-local-scaffold")
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
ROOT_URLCONF = "config.urls"
INSTALLED_APPS = ["assets", "controls", "assessments", "risk", "nonconformities"]
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": config("POSTGRES_DB"),
        "USER": config("POSTGRES_USER"),
        "PASSWORD": config("POSTGRES_PASSWORD"),
        "HOST": config("POSTGRES_HOST"),
        "PORT": config("POSTGRES_PORT", cast=int),
    }
}
TIME_ZONE = "Asia/Kathmandu"
USE_TZ = True
