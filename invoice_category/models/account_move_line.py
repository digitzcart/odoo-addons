from odoo import models, fields


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    category_id = fields.Many2one(
        'invoice.line.category',
        string='Category',
    )
