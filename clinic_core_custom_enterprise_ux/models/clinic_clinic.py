
from odoo import models, fields

class ClinicClinic(models.Model):
    _name = "clinic.clinic"
    _description = "Clinic"

    name = fields.Char(required=True)
    timezone = fields.Char()
    language = fields.Char()
    status = fields.Selection([
        ("active", "Active"),
        ("inactive", "Inactive")
    ], default="active")

    brand_name = fields.Char()
    brand_color = fields.Char()
    logo = fields.Binary()
