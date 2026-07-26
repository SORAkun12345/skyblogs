# AGENTS.md

## Project scope

SkyBlogs is a simple blogging platform, built as the course project for
SE01 Web Engineering (University of Aizu).

- Visitors can browse all posts in reverse chronological order, filter posts
  by author or date, and search posts by title.
- Registered users can log in and publish their own posts.

Data model:

- **users** — registered authors (username, hashed password), from
  `django.contrib.auth`
- **posts** — blog articles (title, text, created_date, author FK)
- **comments** — reader comments (post FK, author FK, text, created_date)

A user can have many posts; each post belongs to exactly one user and can
have many comments.

## Tech stack

- Python 3.12, managed with [uv](https://github.com/astral-sh/uv)
- Django (5.2+)
- SQLite (development database)
- HTMX for dynamic updates (author/date filter, title search) without full
  page reloads

## Repository layout

```
skyblogs/          Django project package (settings, urls, asgi, wsgi)
tests/             Unit tests
manage.py          Django management script
pyproject.toml     Project metadata, dependencies, tool configuration
pytest.ini         pytest / pytest-django configuration
.pylintrc          Pylint configuration
```

The `blog` app follows the standard Django layout (`blog/models.py`,
`blog/views.py`, `blog/forms.py`, `blog/urls.py`, `blog/migrations/`,
`blog/templates/`, `blog/static/`).

## Commands

Always run tools through uv so the project virtualenv is used.

- Setup: `uv sync`
- Run server: `uv run python manage.py runserver`
- Make migrations: `uv run python manage.py makemigrations`
- Apply migrations: `uv run python manage.py migrate`
- Django shell: `uv run python manage.py shell`
- Format code: `uv run black .`
- Lint: `uv run pylint skyblogs tests manage.py`
- Run tests (with coverage): `uv run pytest`

## Conventions

- Keep views thin. A view receives a `request` and returns an
  `HttpResponse`; one view = one clear user action or page.
- Register URL patterns in `urls.py` and give them a `name=` so redirects
  and templates can refer to them by name.
- Use the Django ORM for all database access
  (`Model.objects.filter/exclude/get/order_by`); do not write raw SQL.
- Implement a `__str__()` on every model for readable admin/shell output.
- Follow Black formatting (line length 88) and keep Pylint clean.

## Things that are easy to break

- Model changes require a new migration — run `makemigrations` and commit it.
- Do not edit existing migrations; create a new one instead.
- URL `name=` values are referenced by redirects and templates; renaming one
  can break links elsewhere.

## Change coupling

If you change a model, also check: the migrations, the admin registration,
any views that query it, and the tests.

## Testing expectations

Add or update tests (pytest + pytest-django) for:

- new or changed view functions
- new or changed model behaviour
- URL routing changes

Aim to keep the coverage report clean for application code.

## Workflow

- Work on a feature branch, not directly on `main`.
- Make small, targeted commits with clear messages.
- Before opening a pull request: run `black`, `pylint`, and `pytest`.
- Keep this file and `README.md` up to date when project structure or
  conventions change.
