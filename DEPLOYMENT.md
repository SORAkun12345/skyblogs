# Deploying SkyBlogs

SkyBlogs runs anywhere that can run a Python WSGI application. Static files
are served by [WhiteNoise](https://whitenoise.readthedocs.io/), so no separate
web server is required for CSS/JS.

All environment-specific settings are read from environment variables, so the
same code runs in development and production without edits.

## Environment variables

| Variable              | Required in prod | Example                              | Notes                                              |
|-----------------------|------------------|--------------------------------------|----------------------------------------------------|
| `SECRET_KEY`          | Yes              | `openssl rand -base64 48` output     | Never commit this. A dev default is used if unset. |
| `DEBUG`               | Yes (set to `0`) | `0`                                  | Must be off in production.                          |
| `ALLOWED_HOSTS`       | Yes              | `skyblogs.example.com`               | Comma-separated. Defaults to localhost in dev.     |
| `CSRF_TRUSTED_ORIGINS`| Recommended      | `https://skyblogs.example.com`       | Comma-separated, needed behind HTTPS.              |
| `SECURE_SSL_REDIRECT` | Optional         | `1`                                  | Redirect HTTP→HTTPS (on by default when DEBUG off).|

When `DEBUG=0`, SkyBlogs automatically enables secure cookies, HSTS-friendly
SSL redirect, and the compressed/manifest static-file storage.

## Production steps

```sh
# 1. Install dependencies (uses the locked versions).
uv sync --no-dev

# 2. Configure the environment.
export SECRET_KEY="$(openssl rand -base64 48)"
export DEBUG=0
export ALLOWED_HOSTS="skyblogs.example.com"
export CSRF_TRUSTED_ORIGINS="https://skyblogs.example.com"

# 3. Prepare the database and static files.
uv run python manage.py migrate
uv run python manage.py collectstatic --noinput

# 4. Create an admin user (optional).
uv run python manage.py createsuperuser

# 5. Run behind a production WSGI server (gunicorn shown here).
uv run gunicorn skyblogs.wsgi --bind 0.0.0.0:8000
```

Point your reverse proxy / platform router at port 8000. WhiteNoise serves
everything under `STATIC_URL` directly from `staticfiles/`.

## Platform notes

- **Railway / Render / Fly.io** — set the environment variables in the
  dashboard, use `uv run python manage.py migrate` as a release command and
  `uv run gunicorn skyblogs.wsgi` as the start command.
- **Docker** — base image `python:3.12-slim`, `pip install uv`, `uv sync
  --no-dev`, then the migrate + collectstatic + gunicorn steps above.

## Pre-deploy checklist

```sh
uv run python manage.py check --deploy   # warns about insecure settings
uv run pytest                            # all tests green
uv run black --check .                   # formatting
uv run pylint skyblogs tests manage.py   # lint
```
