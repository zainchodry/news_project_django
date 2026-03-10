from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("editor", "Editor"),
        ("author", "Author"),
        ("reader", "Reader"),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="reader"
    )

    profile_picture = models.ImageField(
        upload_to="profiles/",
        default="profiles/default.png"
    )

    bio = models.TextField(blank=True)

    website = models.URLField(blank=True)

    location = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username