"""Forms for the SkyBlogs blog app."""

from django import forms

from .models import Comment, Post


class PostForm(forms.ModelForm):
    """Create or edit a blog post."""

    class Meta:
        model = Post
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Post title", "autofocus": True}
            ),
            "text": forms.Textarea(
                attrs={"placeholder": "Write your post...", "rows": 10}
            ),
        }


class CommentForm(forms.ModelForm):
    """Add a comment to a post."""

    class Meta:
        model = Comment
        fields = ["text"]
        widgets = {
            "text": forms.Textarea(
                attrs={"placeholder": "Add a comment...", "rows": 3}
            ),
        }
        labels = {"text": ""}
