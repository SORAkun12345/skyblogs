"""URL configuration for the SkyBlogs project."""

from django.contrib import admin
from django.urls import include, path

from blog import views as blog_views

urlpatterns = [
    path("admin/", admin.site.urls),
    # Registration (login/logout/password views come from django.contrib.auth).
    path("accounts/signup/", blog_views.signup, name="signup"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("blog.urls")),
]
