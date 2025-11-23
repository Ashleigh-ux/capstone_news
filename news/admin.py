"""
news/admin.py

Registers the News app models with the Django admin site.
This allows me to manage articles, publishers, and newsletters visually.
"""

from django.contrib import admin
from .models import Publisher, Article, Newsletter


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    """Admin panel settings for Publisher."""
    list_display = ("name",)
    search_fields = ("name",)
    filter_horizontal = ("editors", "journalists")


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Admin panel settings for Article."""
    list_display = ("title", "author", "publisher", "approved", "approved_by", "approved_at")
    list_filter = ("approved", "publisher")
    search_fields = ("title", "body")
    autocomplete_fields = ("author", "publisher", "approved_by")
    ordering = ("-approved_at",)

    def save_model(self, request, obj, form, change):
        """
        Override save_model to automatically set approved_by
        when an editor approves the article from the admin site.
        """
        if obj.approved and not obj.approved_by:
            obj.approved_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    """Admin panel settings for Newsletter."""
    list_display = ("title", "author", "publisher", "created_at")
    search_fields = ("title", "body")
    autocomplete_fields = ("author", "publisher")
    ordering = ("-created_at",)
