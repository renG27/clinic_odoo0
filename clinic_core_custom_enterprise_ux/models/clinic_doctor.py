
from odoo import models, fields

class ClinicDoctor(models.Model):
    _name = "clinic.doctor"
    _description = "Doctor"

    user_id = fields.Many2one("res.users", required=True)
    specialization = fields.Char()
    status = fields.Selection([("active","Active"),("inactive","Inactive")], default="active")
