#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py create_roles
python manage.py create_admin
exec python manage.py runserver 0.0.0.0:8000
