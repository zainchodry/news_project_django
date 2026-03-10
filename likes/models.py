from django.db import models
from django.contrib.auth.models import User
from articles.models import Article


class Reaction(models.Model):

    REACTION_CHOICES = (
        ("like", "Like"),
        ("dislike", "Dislike"),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="reactions"
    )

    reaction = models.CharField(
        max_length=10,
        choices=REACTION_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "article")

    def __str__(self):
        return f"{self.user} - {self.reaction}"