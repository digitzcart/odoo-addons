{
    'name': 'Dig_Template',
    'version': '18.0.1.0.3',
    'summary': 'Custom branded PDF invoice template (Digitzcart)',
    'description': 'An extra, brand-styled PDF invoice template selectable from the invoice Print menu.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Accounting',
    'depends': ['account', 'invoice_category'],
    'data': [
        'report/report_dig_invoice.xml',
        'report/dig_invoice_action.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
