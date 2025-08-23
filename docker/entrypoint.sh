#!/usr/bin/env sh
set -e

# If you don't ship *.map files and Manifest storage fails on them, optionally strip:
# if [ "${STRIP_SOURCEMAPS:-0}" = "1" ]; then
#   find ./static -type f -name "*.min.js" -exec sed -i -E 's@//# sourceMappingURL=.*$@@' {} +
# fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec "$@"