#!/bin/sh
set -e

export DATA_DIR="${DATA_DIR:-/data}"
export DJANGO_SETTINGS_MODULE="${DJANGO_SETTINGS_MODULE:-config.settings}"
mkdir -p "$DATA_DIR/media"

echo "Running migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

# Seed only when the database has no users (first deploy)
USER_COUNT=$(python manage.py shell -c "from django.contrib.auth import get_user_model; print(get_user_model().objects.count())")
if [ "$USER_COUNT" = "0" ]; then
  echo "Seeding initial GFS content..."
  python manage.py seed_gfs_content
fi

echo "Starting Gunicorn on port ${PORT:-8000}..."
exec gunicorn config.wsgi:application \
  --bind "0.0.0.0:${PORT:-8000}" \
  --workers "${WEB_CONCURRENCY:-2}" \
  --threads "${WEB_THREADS:-2}" \
  --timeout 120 \
  --access-logfile - \
  --error-logfile -
