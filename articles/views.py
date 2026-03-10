from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Article
from .forms import ArticleForm
from .decorators import role_required


def article_list(request):

    articles = Article.objects.filter(status="published")

    return render(
        request,
        "articles/article_list.html",
        {"articles": articles}
    )

def article_detail(request, slug):

    article = get_object_or_404(
        Article,
        slug=slug,
        status="published"
    )

    return render(
        request,
        "articles/article_detail.html",
        {"article": article}
    )

@login_required
@role_required(["author", "editor", "admin"])
def create_article(request):

    form = ArticleForm()

    if request.method == "POST":

        form = ArticleForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            article = form.save(commit=False)

            article.author = request.user
            article.status = "pending"

            article.save()

            form.save_m2m()

            return redirect("my_articles")

    return render(
        request,
        "articles/create_article.html",
        {"form": form}
    )

@login_required
def my_articles(request):

    articles = Article.objects.filter(
        author=request.user
    )

    return render(
        request,
        "articles/my_articles.html",
        {"articles": articles}
    )

@login_required
@role_required(["author", "editor", "admin"])
def update_article(request, pk):

    article = get_object_or_404(Article, pk=pk)

    form = ArticleForm(instance=article)

    if request.method == "POST":

        form = ArticleForm(
            request.POST,
            request.FILES,
            instance=article
        )

        if form.is_valid():

            form.save()

            return redirect("my_articles")

    return render(
        request,
        "articles/update_article.html",
        {"form": form}
    )

@login_required
@role_required(["author", "editor", "admin"])
def delete_article(request, pk):

    article = get_object_or_404(Article, pk=pk)

    article.delete()

    return redirect("my_articles")

@login_required
@role_required(["editor", "admin"])
def pending_articles(request):

    articles = Article.objects.filter(
        status="pending"
    )

    return render(
        request,
        "articles/pending_articles.html",
        {"articles": articles}
    )

@login_required
@role_required(["editor", "admin"])
def approve_article(request, pk):

    article = get_object_or_404(Article, pk=pk)

    article.status = "published"

    article.save()

    return redirect("pending_articles")

