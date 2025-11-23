from django.urls import path
from . import views

urlpatterns = [
    # Web pages
    path("", views.home, name="home"),
    path("article/<int:article_id>/", views.article_detail, name="article_detail"),
    path("review/", views.review_articles, name="review_articles"),
    path("approve/<int:article_id>/", views.approve_article, name="approve_article"),

    # API endpoints
    path("api/publishers/", views.api_publishers, name="api_publishers"),
    path("api/articles/", views.api_articles, name="api_articles"),
    path("api/articles/publisher/<int:publisher_id>/", views.api_articles_by_publisher, name="api_articles_by_publisher"),
    path("api/newsletters/", views.api_newsletters, name="api_newsletters"),
]
