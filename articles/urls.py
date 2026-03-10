from django.urls import path
from .views import *

urlpatterns = [

    path("", article_list, name="article_list"),

    path("article/<slug:slug>/",
         article_detail,
         name="article_detail"),

    path("create/",
         create_article,
         name="create_article"),

    path("my-articles/",
         my_articles,
         name="my_articles"),

    path("update/<int:pk>/",
         update_article,
         name="update_article"),

    path("delete/<int:pk>/",
         delete_article,
         name="delete_article"),

    path("pending/",
         pending_articles,
         name="pending_articles"),

    path("approve/<int:pk>/",
         approve_article,
         name="approve_article"),
]