"""
news/models.py

This file defines all the main data models for my News Application.
It includes Publisher, Article, and Newsletter classes.
Each one works together with the custom User model I built earlier
to handle relationships between readers, journalists, and editors.
"""

from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


# I import my custom user model dynamically from settings to avoid circular imports.
User = settings.AUTH_USER_MODEL


class Publisher(models.Model):
    """
    Represents a publication or media organization.

    A publisher can have multiple editors and journalists.
    Readers can subscribe to publishers to receive their content.
    """

    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True, null=True)
    editors = models.ManyToManyField(
        User,
        blank=True,
        related_name="publisher_editors",
        limit_choices_to={"role": "EDITOR"},
        help_text="Editors who manage this publisher."
    )
    journalists = models.ManyToManyField(
        User,
        blank=True,
        related_name="publisher_journalists",
        limit_choices_to={"role": "JOURNALIST"},
        help_text="Journalists who write for this publisher."
    )

    def __str__(self):
        """Return the publisher's name for admin and debug use."""
        return self.name


class Article(models.Model):
    """
    Represents a news article written by a journalist.

    Editors can approve or reject these articles.
    Once approved, they are shared with subscribers via email and X (Twitter).
    """

    title = models.CharField(max_length=200)
    body = models.TextField()
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles"
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="articles_written",
        limit_choices_to={"role": "JOURNALIST"}
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    approved = models.BooleanField(default=False)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="articles_approved",
        limit_choices_to={"role": "EDITOR"}
    )

    def clean(self):
        """
        Defensive validation to ensure data integrity.
        If an article is marked as approved, it must have an editor assigned.
        """
        if self.approved and not self.approved_by:
            raise ValidationError("Approved articles must have an approving editor.")

    def save(self, *args, **kwargs):
        """
        Override save method to automatically set the approval timestamp.
        """
        if self.approved and not self.approved_at:
            self.approved_at = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        """Return a readable string for display."""
        return f"{self.title} by {self.author}"


class Newsletter(models.Model):
    """
    Represents a newsletter created by a journalist.

    Newsletters can belong to a publisher or be independent.
    Readers subscribed to either the publisher or journalist
    will receive these newsletters via email.
    """

    title = models.CharField(max_length=200)
    body = models.TextField()
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="newsletters"
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="newsletters_written",
        limit_choices_to={"role": "JOURNALIST"}
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Readable string for admin and console use."""
        return f"Newsletter: {self.title}"
