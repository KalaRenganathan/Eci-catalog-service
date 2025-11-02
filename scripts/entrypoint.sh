#!/usr/bin/env bash
set -e

python manage.py migrate

# Seed only if there are no products yet
if ! python - <<'PY'
from catalog.models import Product
import sys
sys.exit(0 if Product.objects.exists() else 1)
PY
then
  echo "[catalog] Seeding products from CSV..."
  python manage.py import_products catalog/data/eci_products.csv
else
  echo "[catalog] Products already present; skipping seed."
fi

exec python manage.py runserver 0.0.0.0:8000
