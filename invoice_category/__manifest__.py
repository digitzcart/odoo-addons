{
    'name': 'Invoice Line Category',
    'version': '18.0.1.0.0',
    'summary': 'Add a Category pick-list to invoice line items',
    'description': 'Adds a manageable Category dropdown on each invoice/bill line.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Accounting',
    'depends': ['account'],
    'data': [
        'security/ir.model.access.csv',
        'data/invoice_line_category_data.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
