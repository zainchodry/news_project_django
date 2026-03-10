from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from articles.models import Article
from .models import Bookmark

@login_required
def save_article(request, slug):

    article = get_object_or_404(Article, slug=slug)

    bookmark = Bookmark.objects.filter(
        user=request.user,
        article=article
    ).first()

    if bookmark:
        bookmark.delete()
    else:
        Bookmark.objects.create(
            user=request.user,
            article=article
        )

    return redirect("article_detail", slug=slug)

@login_required
def saved_articles(request):

    bookmarks = Bookmark.objects.filter(
        user=request.user
    ).select_related("article")

    return render(
        request,
        "bookmarks/saved_articles.html",
        {"bookmarks": bookmarks}
    )

