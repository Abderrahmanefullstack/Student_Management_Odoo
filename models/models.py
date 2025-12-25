from odoo import models, fields, api
class StudentManagement(models.Model):
    _name = 'student.management'
    _description = 'Gestion des Étudiants'
    name = fields.Char(string="Nom", required=True)
    prenom = fields.Char(string="Prénom", required=True)
    date_naissance = fields.Date(string="Date de Naissance")
    note_physique = fields.Float(string="Note Physique")
    note_maths = fields.Float(string="Note Maths")
    somme = fields.Float(string="Somme", compute="_compute_resultats", store=True)
    moyenne = fields.Float(string="Moyenne", compute="_compute_resultats", store=True)
    @api.depends('note_physique', 'note_maths')
    def _compute_resultats(self):
        for record in self:
            record.somme = record.note_physique + record.note_maths
            record.moyenne = record.somme / 2 if record.somme > 0 else 0