from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    contact_status = fields.Selection(
        selection=[
            ('new', 'New'),
            ('active', 'Active'),
            ('on_hold', 'On Hold'),
            ('inactive', 'Inactive'),
        ],
        string='Contact Status',
        default='new',
        tracking=True,
        help='Business status of this contact.',
    )
