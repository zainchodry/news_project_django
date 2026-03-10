from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from articles.models import Article
from .models import Reaction

@login_required
def like_article(request, slug):

    article = get_object_or_404(Article, slug=slug)

    reaction = Reaction.objects.filter(
        user=request.user,
        article=article
    ).first()

    if reaction:

        if reaction.reaction == "like":
            reaction.delete()

        else:
            reaction.reaction = "like"
            reaction.save()

    else:

        Reaction.objects.create(
            user=request.user,
            article=article,
            reaction="like"
        )

    return redirect("article_detail", slug=slug)

@login_required
def dislike_article(request, slug):

    article = get_object_or_404(Article, slug=slug)

    reaction = Reaction.objects.filter(
        user=request.user,
        article=article
    ).first()

    if reaction:

        if reaction.reaction == "dislike":
            reaction.delete()

        else:
            reaction.reaction = "dislike"
            reaction.save()

    else:

        Reaction.objects.create(
            user=request.user,
            article=article,
            reaction="dislike"
        )

    return redirect("article_detail", slug=slug)

