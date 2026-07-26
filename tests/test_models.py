"""Tests for the blog models (Post, Comment)."""

import pytest
from django.contrib.auth.models import User

from blog.models import Comment, Post


@pytest.fixture
def author(db):
    return User.objects.create_user(username="alice", password="pw-123456")


@pytest.mark.django_db
def test_post_str(author):
    post = Post.objects.create(title="Hello", text="Body", author=author)
    assert str(post) == "Hello by alice"


@pytest.mark.django_db
def test_post_absolute_url(author):
    post = Post.objects.create(title="Hello", text="Body", author=author)
    assert post.get_absolute_url() == f"/post/{post.pk}/"


@pytest.mark.django_db
def test_posts_ordered_newest_first(author):
    old = Post.objects.create(title="Old", text="x", author=author)
    new = Post.objects.create(title="New", text="y", author=author)
    assert list(Post.objects.all()) == [new, old]


@pytest.mark.django_db
def test_comment_str_and_relation(author):
    post = Post.objects.create(title="Hello", text="Body", author=author)
    comment = Comment.objects.create(post=post, author=author, text="Nice!")
    assert str(comment) == "Comment by alice on Hello"
    assert list(post.comments.all()) == [comment]


@pytest.mark.django_db
def test_deleting_post_cascades_to_comments(author):
    post = Post.objects.create(title="Hello", text="Body", author=author)
    Comment.objects.create(post=post, author=author, text="Nice!")
    post.delete()
    assert Comment.objects.count() == 0
