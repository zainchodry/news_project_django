from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from articles.models import Article
from .models import Comment
from .forms import CommentForm

@login_required
def add_comment(request, slug):

    article = get_object_or_404(Article, slug=slug)

    if request.method == "POST":

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.user = request.user
            comment.article = article

            comment.save()

    return redirect("article_detail", slug=slug)

@login_required
def reply_comment(request, comment_id):

    parent_comment = get_object_or_404(Comment, id=comment_id)

    if request.method == "POST":

        form = CommentForm(request.POST)

        if form.is_valid():

            reply = form.save(commit=False)

            reply.user = request.user
            reply.article = parent_comment.article
            reply.parent = parent_comment

            reply.save()

    return redirect(
        "article_detail",
        slug=parent_comment.article.slug
    )

@login_required
def edit_comment(request, pk):

    comment = get_object_or_404(Comment, pk=pk)

    if comment.user != request.user:
        return redirect("article_list")

    form = CommentForm(instance=comment)

    if request.method == "POST":

        form = CommentForm(
            request.POST,
            instance=comment
        )

        if form.is_valid():
            form.save()

            return redirect(
                "article_detail",
                slug=comment.article.slug
            )

    return render(
        request,
        "comments/edit_comment.html",
        {"form": form}
    )

@login_required
def delete_comment(request, pk):

    comment = get_object_or_404(Comment, pk=pk)

    if comment.user == request.user or request.user.profile.role in ["admin", "editor"]:

        slug = comment.article.slug

        comment.delete()

        return redirect("article_detail", slug=slug)

    return redirect("article_list")
