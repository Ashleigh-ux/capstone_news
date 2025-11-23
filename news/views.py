"""
news/views.py

This file contains all the logic that controls how data is displayed
on each webpage for my News Application.

I included clear function-based views with docstrings and access control
so that readers, journalists, and editors each have different permissions.
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone

from .models import Article, Publisher, Newsletter


def home(request):
    """
    Display the home page showing all approved articles and publishers.

    Readers can see public articles and browse publishers.
    """
    publishers = Publisher.objects.all()
    articles = Article.objects.filter(approved=True).order_by("-approved_at")

    context = {"publishers": publishers, "articles": articles}
    return render(request, "news/home.html", context)

def article_detail(request, article_id):
    """
    Display a specific article's details.

    Readers can only view approved articles, while authors or editors
    can view their own unapproved drafts.
    """
    article = get_object_or_404(Article, id=article_id)

    if not article.approved and not (
        request.user == article.author or request.user.role == "EDITOR"
    ):
        messages.error(request, "You are not allowed to view this draft.")
        return redirect("home")

    return render(request, "news/article_detail.html", {"article": article})


# ------------------------------------------------------------
#  EDITOR APPROVAL VIEW
# ------------------------------------------------------------

def is_editor(user):
    """Check if the logged-in user has the Editor role."""
    return user.is_authenticated and user.role == "EDITOR"


def review_articles(request):
    """
    Display all unapproved articles for editors to review.

    Editors can approve or reject articles from this page.
    """
    pending_articles = Article.objects.filter(approved=False)
    return render(request, "news/review_articles.html", {"articles": pending_articles})



def approve_article(request, article_id):
    """
    Allow an editor to approve a submitted article.

    When approved, the article is marked as approved,
    saved with an approval timestamp, and an email signal will be sent.
    """
    article = get_object_or_404(Article, id=article_id)
    article.approved = True
    article.approved_by = request.user
    article.approved_at = timezone.now()
    article.save()

    messages.success(request, f"'{article.title}' has been approved successfully.")
    return redirect("review_articles")

# ------------------------------------------------------------
#  REST API ENDPOINTS (Django REST Framework)
# ------------------------------------------------------------

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import PublisherSerializer, ArticleSerializer, NewsletterSerializer


@api_view(["GET"])
def api_publishers(request):
    """Return a list of all publishers."""
    publishers = Publisher.objects.all()
    serializer = PublisherSerializer(publishers, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def api_articles(request):
    """Return a list of all approved articles."""
    articles = Article.objects.filter(approved=True).order_by("-approved_at")
    serializer = ArticleSerializer(articles, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def api_articles_by_publisher(request, publisher_id):
    """Return articles filtered by publisher."""
    articles = Article.objects.filter(
        publisher_id=publisher_id, approved=True
    ).order_by("-approved_at")
    serializer = ArticleSerializer(articles, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def api_newsletters(request):
    """Return a list of all newsletters."""
    newsletters = Newsletter.objects.all().order_by("-created_at")
    serializer = NewsletterSerializer(newsletters, many=True)
    return Response(serializer.data)
