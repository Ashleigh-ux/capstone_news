"""
news/signals.py

This file contains Django signals that react when important model events happen.
Here I added logic to send an email to all subscribers whenever an article
is approved by an editor.
"""

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

from .models import Article
from users.models import User


@receiver(post_save, sender=Article)
def notify_subscribers_on_approval(sender, instance, created, **kwargs):
    """
    Signal that sends an email to readers when an article is approved.

    Args:
        sender: The model class that triggered the signal (Article).
        instance: The actual Article object that was saved.
        created: Boolean showing whether it was a new article or an update.
        **kwargs: Any extra keyword arguments from Django's signal system.
    """
    # Only trigger when article has been approved (not on creation)
    if not created and instance.approved:
        subject = f"New Article Approved: {instance.title}"
        message = (
            f"An article titled '{instance.title}' by {instance.author.username} "
            "has just been approved and published.\n\n"
            f"Read it now on the News App!"
        )

        # Gather all readers subscribed to this publisher or journalist
        readers = User.objects.filter(role="READER").distinct()
        subscribers = set()

        # If the article has a publisher, get its subscribers
        if instance.publisher:
            subs = instance.publisher.subscribed_readers.all()
            subscribers.update(subs)

        # Add readers who follow this journalist directly
        journalist_followers = User.objects.filter(
            subscriptions_journalists=instance.author
        )
        subscribers.update(journalist_followers)

        # Convert subscribers to a list of email addresses
        recipient_list = [reader.email for reader in subscribers if reader.email]

        # Send email notifications (console backend prints in terminal)
        if recipient_list:
            send_mail(
                subject,
                message,
                "no-reply@newsapp.com",
                recipient_list,
                fail_silently=True,
            )
            print(f"✅ Sent approval email to {len(recipient_list)} subscribers.")
        else:
            print("⚠️ No subscribers found for this article.")
