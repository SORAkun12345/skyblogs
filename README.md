# SkyBlogs

Course project for SE01 Web Engineering (University of Aizu).

SkyBlogs is a simple blogging platform. Visitors can browse all posts in
reverse chronological order, filter posts by author or date, and search
posts by title — the post list updates live via HTMX without a full page
reload. Registered users can sign up, log in, publish their own posts, and
comment on any post (comments post asynchronously via HTMX too).

## Features

- Public browsing of posts, newest first.
- Live title search and author/date filtering (HTMX, no page reload).
- User registration, login and logout (Django auth).
- Post creation for logged-in users (login-protected).
- Comment threads on each post, posted asynchronously via HTMX.
- Responsive, accessible HTML templates with a full separation of concerns
  (no HTML built in Python).
- Deployment-ready: env-driven settings and WhiteNoise static serving
  (see `DEPLOYMENT.md`).

## Project Outline

Data model (two application tables plus Django's built-in `User`):

- **User** — registered authors. Provided by Django's built-in
  `django.contrib.auth` (username, hashed password).
- **Post** (`blog` app) — blog articles.
- **Comment** (`blog` app) — reader comments on a post.

**Post**

| Field          | Type          | Notes                                   |
|----------------|---------------|-----------------------------------------|
| id             | BigAutoField  | Primary key (auto)                      |
| title          | CharField(100)| Post title                              |
| text           | TextField     | Post body                               |
| created_date   | DateTimeField | Set automatically on creation           |
| author         | ForeignKey    | → `User`, `on_delete=CASCADE`, `posts`  |

**Comment**

| Field          | Type          | Notes                                    |
|----------------|---------------|------------------------------------------|
| id             | BigAutoField  | Primary key (auto)                       |
| post           | ForeignKey    | → `Post`, `on_delete=CASCADE`, `comments`|
| author         | ForeignKey    | → `User`, `on_delete=CASCADE`, `comments`|
| text           | TextField     | Comment body                             |
| created_date   | DateTimeField | Set automatically on creation            |

A user can have many posts (`user.posts`); each post belongs to exactly one
user and can have many comments (`post.comments`). Posts are ordered
newest-first by default (`ordering = ["-created_date"]`).

Main flows: public browsing/search of posts, user registration and login,
post creation for logged-in users, and commenting on posts.

## Environment

- Python 3.12 (managed with [uv](https://github.com/astral-sh/uv))
- Django 5.2+
- HTMX (dynamic search / filtering / commenting without page reloads)
- WhiteNoise + Gunicorn (production static serving and WSGI server)
- SQLite (development database)

### Setup

```sh
uv sync            # create .venv and install all dependencies
uv run python manage.py migrate
uv run python manage.py runserver
```

## Tools

| Tool | Purpose | Configuration |
|------|---------|---------------|
| Black | Code formatting | `[tool.black]` in `pyproject.toml` |
| Pylint (+ pylint-django) | Linting | `.pylintrc` |
| pytest (+ pytest-django) | Unit testing | `pytest.ini` |
| Coverage.py (via pytest-cov) | Test coverage | `[tool.coverage]` in `pyproject.toml` |

### Usage

```sh
uv run black .          # format code
uv run pylint skyblogs tests manage.py   # lint
uv run pytest           # run tests with coverage report
```

## Views / URL API

All views render templates (no HTML is built in Python). The `index` view and
`add_comment` view return a partial template when the request carries the
`HX-Request` header, so HTMX can swap just the relevant fragment.

| URL                             | View              | URL name               | Auth  | Returns                                                        |
|---------------------------------|-------------------|------------------------|-------|----------------------------------------------------------------|
| `/`                             | `index`           | `blog:index`           | —     | Posts (newest first). `?q=`/`?author=`/`?date=` filter; HTMX partial. |
| `/post/<int:post_id>/`          | `post_detail`     | `blog:post-detail`     | —     | One post with comments and a comment form, or 404.             |
| `/post/<int:post_id>/comment/`  | `add_comment`     | `blog:add-comment`     | login | POST a comment; returns the rendered comment (HTMX) or redirect. |
| `/author/<str:author>/`         | `posts_by_author` | `blog:posts-by-author` | —     | All posts by the given username.                               |
| `/new/`                         | `new_post`        | `blog:new-post`        | login | GET: create-post form. POST: save and redirect to the post.    |
| `/accounts/signup/`             | `signup`          | `signup`               | —     | Register a new account, then log in.                           |
| `/accounts/login/`, `/logout/`  | Django auth views | `login`, `logout`      | —     | Built-in login / logout.                                       |

## Repository Layout

```
skyblogs/          Django project package (settings, urls, asgi, wsgi)
blog/              Blog app (models, admin, views, forms, urls, migrations)
blog/templates/    HTML templates (base, pages, HTMX partials, auth)
blog/static/       CSS
tests/             Unit tests (models, views, auth, HTMX)
manage.py          Django management script
pyproject.toml     Project metadata, dependencies, tool configuration
pytest.ini         pytest / pytest-django configuration
.pylintrc          Pylint configuration
DEPLOYMENT.md      Production deployment guide
Procfile           Release + web process definitions for PaaS deploys
```

The virtual environment (`.venv/`), caches, and the SQLite database are
excluded from version control via `.gitignore`.
