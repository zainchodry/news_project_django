from django.urls import path
from .views import *

urlpatterns = [

    path(
        "like/<slug:slug>/",
        like_article,
        name="like_article"
    ),

    path(
        "dislike/<slug:slug>/",
        dislike_article,
        name="dislike_article"
    ),

]