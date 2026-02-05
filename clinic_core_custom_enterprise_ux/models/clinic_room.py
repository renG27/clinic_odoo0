
from odoo import models, fields

class ClinicRoom(models.Model):
    _name = "clinic.room"
    _description = "Room"

    clinic_id = fields.Many2one("clinic.clinic", required=True)
    room_code = fields.Char(required=True)
    default_doctor_id = fields.Many2one("clinic.doctor")
    status = fields.Selection([("active","Active"),("inactive","Inactive")], default="active")
