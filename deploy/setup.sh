#!/bin/bash
# One-time setup: wire the repo to Odoo + install the auto-deploy cron.
set -e
REPO=/opt/odoo/addons
git config --global --add safe.directory "$REPO" 2>/dev/null || true
chmod +x "$REPO/deploy/auto_deploy.sh"

echo ">> (re)creating the Odoo container with the addons folder mounted..."
docker rm -f odoo 2>/dev/null || true
docker run -d --restart unless-stopped -p 8069:8069 --link db:db \
  -v odoo-filestore:/var/lib/odoo -v "$REPO":/mnt/extra-addons \
  --name odoo odoo:18
sleep 5

echo ">> installing the every-minute auto-deploy cron..."
cat > /etc/cron.d/odoo-deploy << 'CRON'
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
* * * * * root /opt/odoo/addons/deploy/auto_deploy.sh >> /var/log/odoo-deploy.log 2>&1
CRON
chmod 644 /etc/cron.d/odoo-deploy

echo ">> applying your current modules now (install/upgrade)..."
"$REPO/deploy/auto_deploy.sh" force || true

echo "============================================================"
echo " Auto-deploy is ON. Now every GitHub push updates Odoo within ~1 min."
echo "============================================================"
