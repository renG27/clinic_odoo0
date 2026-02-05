
from odoo import models, fields

class ClinicOperatingHour(models.Model):
    _name = "clinic.operating.hour"
    _description = "Operating Hour"

    clinic_id = fields.Many2one("clinic.clinic", required=True)
    day_of_week = fields.Selection([
        ("0","Monday"),("1","Tuesday"),("2","Wednesday"),
        ("3","Thursday"),("4","Friday"),("5","Saturday"),("6","Sunday")
    ], required=True)

    open_time = fields.Float()
    close_time = fields.Float()
    is_closed = fields.Boolean(default=False)
    is_holiday = fields.Boolean(default=False)
