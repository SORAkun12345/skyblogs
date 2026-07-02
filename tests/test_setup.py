"""Sanity tests to verify that the project environment works."""

import pytest
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User


def test_settings_load():
    """Django settings can be imported and are configured."""
    from django.conf import settings

    assert settings.ROOT_URLCONF == "skyblogs.urls"


@pytest.mark.django_db
def test_create_user():
    """A user can be created in the test database."""
    user = User(username="sora", password=make_password("test-pass-123"))
    user.save()
    assert User.objects.count() == 1
