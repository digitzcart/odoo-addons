{
    'name': 'To-Do App',
    'version': '18.0.1.3.0',
    'summary': 'A simple to-do task manager',
    'description': 'Your first custom Odoo 18 module: create, track and complete to-do tasks.',
    'author': 'Digitzcart',
    'website': 'https://github.com/digitzcart/odoo-addons',
    'category': 'Productivity',
    'depends': ['base', 'crm'],
    'data': [
        'security/ir.model.access.csv',
        'views/todo_task_views.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
