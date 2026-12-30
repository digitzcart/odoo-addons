{
    'name': 'Digitz Version Label',
    'version': '18.0.1.0.3',
    'summary': 'Show the Digitz system version in the user menu',
    'description': 'Adds a version line (Digitz vX.Y.Z) in the top-right user menu, below the database name.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Tools',
    'depends': ['web'],
    'assets': {
        'web.assets_backend': [
            'digitz_version/static/src/js/digitz_version.js',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
