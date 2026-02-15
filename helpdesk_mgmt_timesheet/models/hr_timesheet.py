###############################################################################
# For copyright and license notices, see __manifest__.py file in root directory
###############################################################################
from odoo import api, fields, models,_
from odoo.exceptions import UserError


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"

    ticket_id = fields.Many2one(
        comodel_name="helpdesk.ticket",
        string="Ticket",
        domain=[("project_id", "!=", False)],
    )
    """ticket_id = fields.Many2one(
        comodel_name="helpdesk.ticket",
        string="Ticket",
        domain=["&",("project_id", "!=", False),('project_id.allow_timesheets', '=', True)],
    )"""
    ticket_partner_id = fields.Many2one(
        comodel_name="res.partner",
        related="ticket_id.partner_id",
        string="Ticket partner",
        store=True,
        compute_sudo=True,
    )

    @api.onchange("ticket_id")
    def onchange_ticket_id(self):
        for record in self:
            if not record.ticket_id:
                continue
            if not record.ticket_id.project_id.allow_timesheets:
                raise UserError(_(
                        "Cannot create timesheet: The project doesn't allow timesheets."
                ))
            record.project_id = record.ticket_id.project_id
            record.task_id = record.ticket_id.task_id
#[18.0][FIX] helpdesk_mgmt_timesheet: Explicit error for projects without timesheets

#Fixes #881
