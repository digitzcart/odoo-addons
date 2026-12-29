from odoo import models, fields


class InvoiceLineCategory(models.Model):
    _name = 'invoice.line.category'
    _description = 'Invoice Line Category'
    _order = 'name'

    name = fields.Char(string='Category', required=True)
    active = fields.Boolean(default=True)
