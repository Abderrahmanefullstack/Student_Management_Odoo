from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Student(models.Model):
    _name = 'student.student'
    _description = 'Etudiant'
    _inherits = {'res.partner': 'partner_id'}

    partner_id = fields.Many2one(
        'res.partner',
        string='Contact',
        required=True,
        ondelete='cascade'
    )

    # Tes champs de notes
    prenom = fields.Char(string="Prénom")
    date_naissance = fields.Date(string="Date de Naissance")
    note_physique = fields.Float(string="Note Physique")
    note_maths = fields.Float(string="Note Maths")
    somme = fields.Float(string="Somme", compute="_compute_resultats", store=True)
    moyenne = fields.Float(string="Moyenne", compute="_compute_resultats", store=True)

    # Gestion du statut
    student_code = fields.Char('Code Etudiant')
    is_applicant = fields.Boolean('Etudiant à inscrire', default=True)
    is_official_student = fields.Boolean('Etudiant officiel', default=False)

    inscription_ids = fields.One2many(
        'student.inscription', 'student_id', string='Inscriptions',ondelete='cascade'
    )

    @api.depends('note_physique', 'note_maths')
    def _compute_resultats(self):
        for record in self:
            p = record.note_physique or 0.0
            m = record.note_maths or 0.0
            record.somme = p + m
            record.moyenne = record.somme / 2 if record.somme > 0 else 0

    def action_go_to_filiere(self):
        """Étape 2 : depuis l'étudiant, aller à la filière."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Filière',
            'res_model': 'student.filiere',
            'view_mode': 'list,form',
            'target': 'current',
            'context': {
                # pour pré-remplir plus tard l'inscription
                'default_student_id': self.id,
            },
        }
