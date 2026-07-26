"""URL patterns for the SkyBlogs blog app."""

from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
    path("post/<int:post_id>/", views.post_detail, name="post-detail"),
    path("post/<int:post_id>/comment/", views.add_comment, name="add-comment"),
    path("author/<str:author>/", views.posts_by_author, name="posts-by-author"),
    path("new/", views.new_post, name="new-post"),
]
