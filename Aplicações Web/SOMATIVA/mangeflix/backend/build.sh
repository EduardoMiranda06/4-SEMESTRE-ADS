#!/usr/bin/env bash
# Build command do host (Render/Railway): instala, coleta estáticos, migra e popula filmes
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py seed_filmes
