"""
news/apps.py

App configuration for the News application.
I use the ready() method to connect my signals automatically when the app loads.
"""

from django.apps import AppConfig


class NewsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "news"

    def ready(self):
        """Import signals when the app is ready."""
        import news.signals  # noqa: F401
