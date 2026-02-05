
from odoo import models, fields

class ClinicAuditLog(models.Model):
    _name = "clinic.audit.log"
    _description = "Audit Log"

    event = fields.Char()
    model_name = fields.Char()
    res_id = fields.Integer()
    user_id = fields.Many2one("res.users")
    reason = fields.Char()
    old_value = fields.Text()
    new_value = fields.Text()
    metadata = fields.Text()
