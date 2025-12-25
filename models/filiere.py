from odoo import models, fields, api

class Filiere(models.Model):
    _name = 'student.filiere'
    _description = 'Filiere'

    name = fields.Char('Nom de la filière', required=True)
    code = fields.Char('Code')
    description = fields.Text('Description')

    inscription_ids = fields.One2many(
        'student.inscription', 'filiere_id', string='Inscriptions'
    )

    def action_go_to_inscription(self):
        """Étape 3 : depuis la filière, aller à l'inscription."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Inscription',
            'res_model': 'student.inscription',
            'view_mode': 'form',
            'target': 'current',
            'context': {
                'default_filiere_id': self.id,
                # si l'étudiant a été passé dans le contexte précédent :
                'default_student_id': self.env.context.get('default_student_id'),
                'default_annee_courante': True,
            },
        }
