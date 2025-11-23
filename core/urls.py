"""
core/urls.py

Main URL configuration for the News Application.

This file connects the project-level URLs to the app-level routes.
It includes the Django admin site and the URLs from the 'news' app.
"""

from django.contrib import admin
from django.urls import path, include  # ← include is required here

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("news.urls")),  # ← include your app URLs inside the list
]
