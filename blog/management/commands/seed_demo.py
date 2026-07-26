"""Populate the database with demo users, posts and comments.

Usage:
    uv run python manage.py seed_demo          # add demo data
    uv run python manage.py seed_demo --reset  # wipe posts/comments first

Creates three demo users (sora, mei, ken), all with the password
``demo12345``, so you can log in and show authoring/commenting live.
"""

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from blog.models import Comment, Post

DEMO_PASSWORD = "demo12345"

USERS = ["sora", "mei", "ken"]

POSTS = [
    ("sora", "Django 6でブログを作る",
     "はじめてのDjangoプロジェクト。モデルとビューの基本をまとめました。ORMが本当に便利。"),
    ("mei", "HTMXで画面をなめらかに",
     "ページ全体をリロードせずに検索結果やコメントを更新できる。"
     "JSをほとんど書かずに済むのが最高。"),
    ("ken", "会津の夏を歩く",
     "キャンパス周辺の散歩コース。朝の空気が気持ちいい季節になってきました。"),
    ("sora", "テストを書く習慣",
     "pytestでモデルとビューを網羅。カバレッジ97%を維持できると安心感が違う。"),
    ("mei", "デプロイまでが開発",
     "WhiteNoiseとGunicornで本番配信。環境変数で設定を切り替える構成にした。"),
]

COMMENTS = [
    ("HTMXで画面をなめらかに", "sora", "まさにこれを探してました。参考になります！"),
    ("HTMXで画面をなめらかに", "ken", "hx-swapの使い分けが勉強になった。"),
]


class Command(BaseCommand):
    help = "Populate the database with demo users, posts and comments."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing posts and comments before seeding.",
        )

    def handle(self, *args, **options):
        if options["reset"]:
            Comment.objects.all().delete()
            Post.objects.all().delete()
            self.stdout.write("Cleared existing posts and comments.")

        users = {}
        for name in USERS:
            user, created = User.objects.get_or_create(username=name)
            user.set_password(DEMO_PASSWORD)
            user.save()
            users[name] = user
            if created:
                self.stdout.write(f"Created user {name!r}.")

        posts = {}
        for author, title, text in POSTS:
            post, _ = Post.objects.get_or_create(
                title=title, defaults={"text": text, "author": users[author]}
            )
            posts[title] = post

        for title, author, text in COMMENTS:
            Comment.objects.get_or_create(
                post=posts[title], author=users[author], text=text
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Done. {Post.objects.count()} posts, "
                f"{Comment.objects.count()} comments. "
                f"Log in as any of {', '.join(USERS)} / password {DEMO_PASSWORD}."
            )
        )
