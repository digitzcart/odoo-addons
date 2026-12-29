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

    def action_create_opportunity(self):
        """Convert this task into a CRM opportunity and link it back."""
        self.ensure_one()
        lead = self.env['crm.lead'].create({
            'name': self.name,
            'type': 'opportunity',
            'description': self.description or False,
            'user_id': self.user_id.id or False,
        })
        self.opportunity_id = lead.id
        return {
            'name': 'Opportunity',
            'type': 'ir.actions.act_window',
            'res_model': 'crm.lead',
            'res_id': lead.id,
            'view_mode': 'form',
            'target': 'current',
        }
