
from odoo import models, fields, api
from datetime import date

class ClinicPatient(models.Model):
    _name = "clinic.patient"
    _description = "Patient"

    full_name = fields.Char(required=True)
    user_id = fields.Many2one("res.users", required=True)
    date_of_birth = fields.Date(required=True)

    age_years = fields.Integer(compute="_compute_age", store=True)
    age_label = fields.Char(compute="_compute_age", store=True)

    @api.depends("date_of_birth")
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.date_of_birth:
                age = today.year - rec.date_of_birth.year
                rec.age_years = age
                rec.age_label = f"{age} years"
            else:
                rec.age_years = 0
                rec.age_label = "Unknown"
