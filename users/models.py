# users/models.py
"""
Custom user model for role-based access in the News app.

I kept this lean and explicit: roles live on the user, and the reader-specific
fields (subscriptions) are nulled/cleared if the user is not a Reader. For
journalists, their authored content is accessible via reverse relations:
- user.published_articles (from news.Article.author)
- user.published_newsletters (from news.Newsletter.author)

This keeps the database normalized and avoids duplicate linkage.
"""

from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models


class User(AbstractUser):
    """
    Custom user with role-based behavior.

    Roles:
        - READER: may subscribe to Publishers and Journalists.
        - JOURNALIST: may author Articles and Newsletters.
        - EDITOR: may approve and manage Articles/Newsletters.

    Notes:
        * For Readers, subscriptions fields are used.
        * For Journalists/Editors, those subscription fields are cleared on save
          to keep data consistent with the role.
    """

    class Role(models.TextChoices):
        READER = "READER", "Reader"
        JOURNALIST = "JOURNALIST", "Journalist"
        EDITOR = "EDITOR", "Editor"

    role = models.CharField(
        max_length=16,
        choices=Role.choices,
        default=Role.READER,
        help_text="Determines what the user can do in the system.",
    )

    # Reader-focused fields (cleared when role != READER)
    # These M2M targets are declared with string labels to avoid circular imports.
    subscriptions_publishers = models.ManyToManyField(
        "news.Publisher",
        blank=True,
        related_name="subscribed_readers",
        help_text="Publishers this reader follows.",
    )
    subscriptions_journalists = models.ManyToManyField(
        "self",
        symmetrical=False,
        blank=True,
        related_name="reader_subscribers",
        limit_choices_to={"role": Role.JOURNALIST},
        help_text="Journalists this reader follows.",
    )

    def clean(self) -> None:
        """
        Validate the user according to the chosen role.

        I ensure that only readers carry subscription data. Attempting to assign
        subscriptions for non-readers will raise a validation error (defensive coding).
        """
        super().clean()
        if self.role != self.Role.READER:
            # If someone tries to set subscriptions for a non-reader, flag it early.
            if self.pk and (
                self.subscriptions_publishers.exists()
                or self.subscriptions_journalists.exists()
            ):
                raise ValidationError(
                    "Only users with the READER role may hold subscriptions."
                )

    def save(self, *args, **kwargs) -> None:
        """
        Persist the user and clear reader-only fields when applicable.

        I chose a clear-on-save pattern so that role flips always leave the DB
        in a consistent state even if validation was bypassed.
        """
        super().save(*args, **kwargs)
        if self.role != self.Role.READER:
            self.subscriptions_publishers.clear()
            self.subscriptions_journalists.clear()

    def __str__(self) -> str:
        """Human-friendly name for admin lists."""
        return f"{self.username} ({self.role})"
