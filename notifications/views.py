from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notifications_list(request):

    notifications = Notification.objects.filter(
        receiver=request.user
    ).order_by("-created_at")

    return render(
        request,
        "notifications/notifications.html",
        {"notifications": notifications}
    )

@login_required
def mark_as_read(request, pk):

    notification = Notification.objects.get(
        id=pk,
        receiver=request.user
    )

    notification.is_read = True
    notification.save()

    return redirect("notifications_list")

