"""Admin registrations for the SkyBlogs blog app."""

from django.contrib import admin

from .models import Comment, Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_date")
    list_filter = ("author", "created_date")
    search_fields = ("title", "text")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("post", "author", "created_date")
    list_filter = ("author", "created_date")
    search_fields = ("text",)
