from django.urls import path
from .views import *

urlpatterns = [

    path(
        "add/<slug:slug>/",
        add_comment,
        name="add_comment"
    ),

    path(
        "reply/<int:comment_id>/",
        reply_comment,
        name="reply_comment"
    ),

    path(
        "edit/<int:pk>/",
        edit_comment,
        name="edit_comment"
    ),

    path(
        "delete/<int:pk>/",
        delete_comment,
        name="delete_comment"
    ),

]