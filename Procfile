release: python manage.py migrate && python manage.py collectstatic --noinput
web: gunicorn skyblogs.wsgi --bind 0.0.0.0:${PORT:-8000}
