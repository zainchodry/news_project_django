from django.urls import path
from .views import *

urlpatterns = [

    path(
        "",
        notifications_list,
        name="notifications_list"
    ),

    path(
        "read/<int:pk>/",
        mark_as_read,
        name="mark_notification_read"
    ),

]