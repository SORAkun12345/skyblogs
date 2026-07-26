"""Database models for the SkyBlogs blog app."""

from django.conf import settings
from django.db import models
from django.urls import reverse


class Post(models.Model):
    """A single blog article written by a registered user."""

    title = models.CharField(max_length=100)
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )

    class Meta:
        ordering = ["-created_date"]  # newest first

    def __str__(self):
        return f"{self.title} by {self.author}"

    def get_absolute_url(self):
        """URL of this post's detail page."""
        return reverse("blog:post-detail", args=[self.pk])


class Comment(models.Model):
    """A reader comment attached to a single post."""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_date"]  # oldest first, conversation order

    def __str__(self):
        return f"Comment by {self.author} on {self.post.title}"
