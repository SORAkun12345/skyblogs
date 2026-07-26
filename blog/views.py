"""View functions for the SkyBlogs blog app.

Views are kept thin: each one handles a single user action or page and
returns an ``HttpResponse`` produced by rendering a template (no HTML is
built in Python). Dynamic pieces (title search, author/date filtering and
comment posting) are updated without full page reloads via HTMX; when a
request carries the ``HX-Request`` header only the relevant partial template
is returned.
"""

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommentForm, PostForm
from .models import Post


def _is_htmx(request):
    """Return True when the request was issued by HTMX."""
    return request.headers.get("HX-Request") == "true"


def index(request):
    """Home page: list posts, newest first, with search and date filter.

    URL:     /
    Query:   q       — case-insensitive title search (optional)
             author  — filter by author username (optional)
             date    — filter by creation date YYYY-MM-DD (optional)
    Returns: full page, or just the post-list partial for HTMX requests.
    """
    posts = Post.objects.select_related("author").all()

    query = request.GET.get("q", "").strip()
    author = request.GET.get("author", "").strip()
    date = request.GET.get("date", "").strip()

    if query:
        posts = posts.filter(title__icontains=query)
    if author:
        posts = posts.filter(author__username=author)
    if date:
        posts = posts.filter(created_date__date=date)

    context = {"posts": posts, "q": query, "author": author, "date": date}
    if _is_htmx(request):
        return render(request, "blog/_post_list.html", context)
    return render(request, "blog/index.html", context)


def post_detail(request, post_id):
    """Show a single post together with its comments and a comment form.

    URL:     /post/<int:post_id>/
    Args:    post_id (int) — primary key of the post.
    Returns: the post detail page, or 404 if the post does not exist.
    """
    post = get_object_or_404(Post.objects.select_related("author"), pk=post_id)
    context = {"post": post, "comment_form": CommentForm()}
    return render(request, "blog/post_detail.html", context)


def posts_by_author(request, author):
    """List all posts written by one author.

    URL:     /author/<str:author>/
    Args:    author (str) — the author's username.
    Returns: a page listing that author's posts.
    """
    posts = Post.objects.select_related("author").filter(author__username=author)
    return render(
        request,
        "blog/posts_by_author.html",
        {"posts": posts, "author": author},
    )


@login_required
def new_post(request):
    """Create a new post (requires login).

    URL:     /new/
    Returns: on GET, the create-post form;
             on POST, saves the post and redirects to its detail page.
    """
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect(post)
    else:
        form = PostForm()
    return render(request, "blog/post_form.html", {"form": form})


@login_required
def add_comment(request, post_id):
    """Add a comment to a post (requires login, POST only, HTMX-friendly).

    URL:     /post/<int:post_id>/comment/
    Returns: the rendered new comment (HTMX partial), or a redirect back to
             the post for a non-HTMX request.
    """
    post = get_object_or_404(Post, pk=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
        if _is_htmx(request):
            return render(request, "blog/_comment.html", {"comment": comment})
    return redirect(post)


def signup(request):
    """Register a new user account and log them in.

    URL:     /accounts/signup/
    Returns: on GET, the signup form;
             on POST, creates the account, logs in and redirects home.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("blog:index")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
