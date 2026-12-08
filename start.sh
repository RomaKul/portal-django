#!/usr/bin/env bash
# Команда запуску на сервері: міграції, статика, адміністратор, gunicorn
set -e
python manage.py migrate --noinput
python manage.py collectstatic --noinput
# Створює суперкористувача зі змінних DJANGO_SUPERUSER_*; якщо він уже є або змінних немає — іде далі
python manage.py createsuperuser --noinput || true
exec gunicorn mysite.wsgi:application --bind 0.0.0.0:${PORT:-8000}