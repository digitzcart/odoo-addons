# Auto-deploy

`auto_deploy.sh` runs every minute (via `/etc/cron.d/odoo-deploy`). When it sees
a new commit on `main`, it pulls, then installs/upgrades every module folder in
this repo and restarts Odoo. Set it up once with:

    sudo bash /opt/odoo/addons/deploy/setup.sh
