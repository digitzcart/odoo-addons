{
    'name': 'Digitz Theme',
    'version': '18.0.1.0.0',
    'summary': 'Corporate indigo theme for the Odoo backend',
    'description': 'A clean, professional indigo/cyan theme for the Odoo 18 web client.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Theme/Backend',
    'depends': ['web'],
    'assets': {
        'web.assets_backend': [
            'digitz_theme/static/src/scss/backend.scss',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
