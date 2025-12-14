from odoo import models, fields

class walkin_register_table(models.Model):
  _name = "walkin.register"
  _description = "Walkin_register model/table"

  description = fields.Text()
  age = fields.Integer()
  name = fields.Char(string="Visitor Name", required=True)
  date = fields.Date(string="Check in date", default=fields.Date.today, required=True)
  phone_number = fields.Char(string="Contact number")
  email = fields.Char(string="Email")
  company = fields.Many2one('res.partner', string="Company/Organization")
  sector = fields.Char(string="Sector")
  purpose = fields.Text(string="Purpose of Visit")
  person_to_meet = fields.Many2one('res.partner', string="Person to Meet")
  check_in = fields.Datetime(string="Check-in Time", default=fields.Datetime.now)
  check_out = fields.Datetime(string="Check-out Time")
  id_number = fields.Char(string="ID/Passport Number")
  badge_number = fields.Char(string="Badge Number")
