"""Tests for the blog views, including auth and HTMX behaviour."""

import pytest
from django.contrib.auth.models import User

from blog.models import Comment, Post

HTMX = {"HTTP_HX_REQUEST": "true"}


@pytest.fixture
def author(db):
    return User.objects.create_user(username="alice", password="pw-123456")


@pytest.fixture
def posts(author):
    return [
        Post.objects.create(title="Django tips", text="a", author=author),
        Post.objects.create(title="HTMX guide", text="b", author=author),
    ]


@pytest.mark.django_db
def test_index_lists_posts(client, posts):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Django tips" in resp.content
    assert b"HTMX guide" in resp.content


@pytest.mark.django_db
def test_index_title_search(client, posts):
    resp = client.get("/", {"q": "htmx"})
    assert b"HTMX guide" in resp.content
    assert b"Django tips" not in resp.content


@pytest.mark.django_db
def test_index_htmx_returns_partial(client, posts):
    resp = client.get("/", {"q": "django"}, **HTMX)
    assert resp.status_code == 200
    # Partial has the list but not the full page chrome (no <html>/header).
    assert b"post-list" in resp.content
    assert b"<html" not in resp.content


@pytest.mark.django_db
def test_index_author_filter(client, posts):
    bob = User.objects.create_user(username="bob", password="pw-123456")
    Post.objects.create(title="Bob's post", text="c", author=bob)
    resp = client.get("/", {"author": "bob"})
    assert b"Bob&#x27;s post" in resp.content or b"Bob's post" in resp.content
    assert b"Django tips" not in resp.content


@pytest.mark.django_db
def test_index_date_filter_no_match(client, posts):
    resp = client.get("/", {"date": "1999-01-01"})
    assert b"No posts found." in resp.content


@pytest.mark.django_db
def test_add_comment_non_htmx_redirects(client, author, posts):
    client.force_login(author)
    resp = client.post(f"/post/{posts[0].pk}/comment/", {"text": "Plain"})
    assert resp.status_code == 302
    assert resp.url == posts[0].get_absolute_url()
    assert Comment.objects.filter(text="Plain").exists()


@pytest.mark.django_db
def test_post_detail_ok_and_404(client, posts):
    ok = client.get(f"/post/{posts[0].pk}/")
    assert ok.status_code == 200
    assert b"Django tips" in ok.content
    assert client.get("/post/99999/").status_code == 404


@pytest.mark.django_db
def test_posts_by_author(client, author, posts):
    resp = client.get(f"/author/{author.username}/")
    assert resp.status_code == 200
    assert b"Django tips" in resp.content


@pytest.mark.django_db
def test_new_post_requires_login(client):
    resp = client.get("/new/")
    assert resp.status_code == 302
    assert "/accounts/login/" in resp.url


@pytest.mark.django_db
def test_new_post_creates_and_redirects(client, author):
    client.force_login(author)
    resp = client.post("/new/", {"title": "Fresh", "text": "Body text"})
    post = Post.objects.get(title="Fresh")
    assert post.author == author
    assert resp.status_code == 302
    assert resp.url == post.get_absolute_url()


@pytest.mark.django_db
def test_add_comment_htmx(client, author, posts):
    client.force_login(author)
    resp = client.post(f"/post/{posts[0].pk}/comment/", {"text": "First!"}, **HTMX)
    assert resp.status_code == 200
    assert b"First!" in resp.content
    assert Comment.objects.filter(post=posts[0], text="First!").exists()


@pytest.mark.django_db
def test_add_comment_requires_login(client, posts):
    resp = client.post(f"/post/{posts[0].pk}/comment/", {"text": "Hi"})
    assert resp.status_code == 302
    assert Comment.objects.count() == 0


@pytest.mark.django_db
def test_signup_creates_user_and_logs_in(client):
    resp = client.post(
        "/accounts/signup/",
        {
            "username": "bob",
            "password1": "s3cret-pass-99",
            "password2": "s3cret-pass-99",
        },
    )
    assert resp.status_code == 302
    assert User.objects.filter(username="bob").exists()
    # User is logged in after signup.
    assert client.get("/new/").status_code == 200


@pytest.mark.django_db
def test_login_page_renders(client):
    assert client.get("/accounts/login/").status_code == 200
