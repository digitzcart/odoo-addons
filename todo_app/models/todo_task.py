from odoo import models, fields


class TodoTask(models.Model):
    _name = 'todo.task'
    _description = 'To-Do Task'
    _order = 'sequence, id'

    name = fields.Char(string='Title', required=True)
    opportunity_id = fields.Many2one(
        'crm.lead',
        string='Opportunity',
        domain="[('type', '=', 'opportunity')]",
    )
    description = fields.Text(string='Description')
    sequence = fields.Integer(default=10)
    deadline = fields.Date(string='Deadline')
    user_id = fields.Many2one(
        'res.users',
        string='Assigned To',
        default=lambda self: self.env.user,
    )
    priority = fields.Selection(
        [('0', 'Low'), ('1', 'Medium'), ('2', 'High')],
        string='Priority', default='1')
    state = fields.Selection(
        [('todo', 'To Do'), ('in_progress', 'In Progress'), ('done', 'Done')],
        string='Status', default='todo')
    is_done = fields.Boolean(string='Completed')
