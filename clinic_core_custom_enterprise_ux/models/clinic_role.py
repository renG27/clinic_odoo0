
from odoo import models, fields

class ClinicRole(models.Model):
    _name = "clinic.role"
    _description = "Clinic Role"

    name = fields.Char(required=True)
    scope = fields.Selection([("platform","Platform"),("clinic","Clinic")])
    permission_json = fields.Text()
