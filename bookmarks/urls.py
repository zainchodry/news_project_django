from django.urls import path
from .views import *

urlpatterns = [

    path(
        "save/<slug:slug>/",
        save_article,
        name="save_article"
    ),

    path(
        "saved/",
        saved_articles,
        name="saved_articles"
    ),

]