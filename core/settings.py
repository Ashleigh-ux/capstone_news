"""
core/settings.py

Django settings for the News Application Capstone Project.

I used PEP 8 formatting, clear docstrings, and comments so this file is readable.
These settings prepare the project for role-based access, REST API endpoints,
and email notifications when editors approve articles.
"""

from pathlib import Path
import os

# ------------------------------------------------------------
# BASE DIRECTORY
# ------------------------------------------------------------
# I used Path from pathlib so all paths are OS-independent.
BASE_DIR = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------
# SECURITY SETTINGS
# ------------------------------------------------------------
SECRET_KEY = "django-insecure-replace-this-with-your-own"
DEBUG = True
ALLOWED_HOSTS = []

# ------------------------------------------------------------
# APPLICATION DEFINITION
# ------------------------------------------------------------
INSTALLED_APPS = [
    # Default Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party packages
    "rest_framework",        # For building the RESTful API

    # Local apps
    "users",                 # Custom user model with roles
    "news",                  # Articles, Publishers, Newsletters
]

# ------------------------------------------------------------
# CUSTOM USER MODEL
# ------------------------------------------------------------
# I replaced Django’s default user with our own so we can add roles and
# subscription logic in users/models.py.
AUTH_USER_MODEL = "users.User"

# ------------------------------------------------------------
# MIDDLEWARE CONFIGURATION
# ------------------------------------------------------------
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ------------------------------------------------------------
# URLS AND WSGI
# ------------------------------------------------------------
ROOT_URLCONF = "core.urls"
WSGI_APPLICATION = "core.wsgi.application"

# ------------------------------------------------------------
# TEMPLATES CONFIGURATION
# ------------------------------------------------------------
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # custom templates folder
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# ------------------------------------------------------------
# DATABASE CONFIGURATION (default SQLite for development)
# ------------------------------------------------------------
# I’ll migrate this to MariaDB later, as the brief requires.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# ------------------------------------------------------------
# PASSWORD VALIDATION
# ------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# ------------------------------------------------------------
# INTERNATIONALIZATION
# ------------------------------------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# ------------------------------------------------------------
# STATIC FILES
# ------------------------------------------------------------
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

# ------------------------------------------------------------
# EMAIL BACKEND
# ------------------------------------------------------------
# For now I use Django’s console backend so emails print to the terminal
# when an editor approves an article.
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# ------------------------------------------------------------
# REST FRAMEWORK SETTINGS
# ------------------------------------------------------------
# I defined default authentication and permissions for API access.
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}

# ------------------------------------------------------------
# DEFAULT AUTO FIELD
# ------------------------------------------------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
