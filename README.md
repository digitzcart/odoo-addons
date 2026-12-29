# odoo-addons

Custom Odoo 18 modules for the digitzcart test server.

## Modules
- **todo_app** — a simple to-do task manager (first custom module).

## Deploy
On the server, this repo is cloned into `/opt/odoo/addons`, which is mounted
into the Odoo container at `/mnt/extra-addons`. To update:
`cd /opt/odoo/addons && git pull && docker restart odoo`
then in Odoo: Apps - Update Apps List - install/upgrade the module.
