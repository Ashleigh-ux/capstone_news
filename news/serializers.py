"""
news/serializers.py

This file converts model data into JSON so external clients
can interact with the News Application through APIs.
"""

from rest_framework import serializers
from .models import Publisher, Article, Newsletter


class PublisherSerializer(serializers.ModelSerializer):
    """Serialize Publisher objects into JSON."""
    class Meta:
        model = Publisher
        fields = ["id", "name", "description"]


class ArticleSerializer(serializers.ModelSerializer):
    """Serialize Article objects with related fields."""
    author = serializers.StringRelatedField()
    publisher = serializers.StringRelatedField()

    class Meta:
        model = Article
        fields = [
            "id",
            "title",
            "body",
            "author",
            "publisher",
            "approved",
            "approved_by",
            "approved_at",
            "created_at",
        ]


class NewsletterSerializer(serializers.ModelSerializer):
    """Serialize Newsletter objects."""
    author = serializers.StringRelatedField()
    publisher = serializers.StringRelatedField()

    class Meta:
        model = Newsletter
        fields = ["id", "title", "body", "author", "publisher", "created_at"]
