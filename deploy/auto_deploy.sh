#!/bin/bash
# Auto-deploy: when GitHub has a new commit, pull it and upgrade Odoo.
exec 9>/tmp/odoo-deploy.lock
flock -n 9 || exit 0
REPO=/opt/odoo/addons
FORCE="$1"
cd "$REPO" 2>/dev/null || exit 0
git config --global --add safe.directory "$REPO" 2>/dev/null || true
git fetch origin main -q 2>/dev/null || exit 0
LOCAL=$(git rev-parse HEAD 2>/dev/null)
REMOTE=$(git rev-parse origin/main 2>/dev/null)
if [ "$FORCE" != "force" ] && [ "$LOCAL" = "$REMOTE" ]; then exit 0; fi
git reset --hard origin/main -q
DB=$(docker exec db psql -U odoo -d postgres -tAc \
  "SELECT datname FROM pg_database WHERE datname NOT IN ('postgres','template0','template1') ORDER BY datname LIMIT 1;" \
  2>/dev/null | tr -d '[:space:]')
MODULES=$(find "$REPO" -maxdepth 1 -mindepth 1 -type d ! -name deploy ! -name '.git' -printf '%f,' | sed 's/,$//')
echo "$(date) deploying commit=$REMOTE db=$DB modules=$MODULES"
if [ -n "$DB" ] && [ -n "$MODULES" ]; then
  docker stop odoo >/dev/null 2>&1
  docker run --rm --link db:db -v odoo-filestore:/var/lib/odoo -v "$REPO":/mnt/extra-addons \
    odoo:18 -i "$MODULES" -u "$MODULES" -d "$DB" --stop-after-init >/dev/null 2>&1
  docker start odoo >/dev/null 2>&1
else
  docker restart odoo >/dev/null 2>&1
fi
echo "$(date) deploy complete"
