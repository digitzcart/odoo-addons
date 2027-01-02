{
    'name': 'Digitz Core',
    'version': '18.0.1.0.0',
    'summary': 'Digitz core customizations for Odoo',
    'description': 'Digitz Core - foundational module holding Digitzcart customizations. '
                   'Currently adds a Contact Status pick list (New / Active / On Hold / Inactive) '
                   'to the contact form, the contacts list and the search filters.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Contacts',
    'depends': ['contacts'],
    'data': [
        'views/res_partner_views.xml',
    ],
    'application': False,
    'installable': True,
    'license': 'LGPL-3',
}
