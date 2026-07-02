# SkyBlogs

Course project for SE01 Web Engineering (University of Aizu).

SkyBlogs is a simple blogging platform. Visitors can browse all posts in
reverse chronological order, filter posts by author or date, and search
posts by title. Registered users can log in and publish their own posts.

## Project Outline

Planned data model:

- **users** — registered authors (username, hashed password)
- **posts** — blog articles (title, text, created date, author FK)

Main flows: public browsing/search of posts, user registration and login,
and post creation for logged-in users.

## Environment

- Python 3.12 (managed with [uv](https://github.com/astral-sh/uv))
- Django 5.2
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

## Repository Layout

```
skyblogs/          Django project package (settings, urls, asgi, wsgi)
tests/             Unit tests
manage.py          Django management script
pyproject.toml     Project metadata, dependencies, tool configuration
pytest.ini         pytest / pytest-django configuration
.pylintrc          Pylint configuration
```

The virtual environment (`.venv/`), caches, and the SQLite database are
excluded from version control via `.gitignore`.
