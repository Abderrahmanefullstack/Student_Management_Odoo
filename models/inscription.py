from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class Inscription(models.Model):
    _name = "student.inscription"
    _description = "Inscription Etudiant"

    student_id = fields.Many2one(
        "student.student",
        string="Etudiant",
        required=True,
    )
    filiere_id = fields.Many2one(
        "student.filiere",
        string="Filiere",
        required=True,
    )
    date_inscription = fields.Date(
        string="Date inscription",
        default=fields.Date.context_today,
        required=True,
    )
    annee_courante = fields.Boolean(
        string="Année courante",
        default=True,
        required=True,
    )
    state = fields.Selection(
        [
            ("draft", "Brouillon"),
            ("done", "Validée"),
        ],
        string="Etat",
        default="draft",
        required=True,
    )

    @api.constrains("annee_courante")
    def _check_annee_courante(self):
        for rec in self:
            if not rec.annee_courante:
                raise ValidationError(_('Le champ "Année courante" doit être coché.'))

    def action_valider_inscription(self):
        # Change l'état à 'done' (Validée)
        self.write({"state": "done"})

        if self.student_id:
            self.student_id.write({"is_official_student": True, "is_applicant": False})

        # On retourne la vue liste des inscriptions
        return {
            "type": "ir.actions.act_window",
            "res_model": "student.inscription",
            "view_mode": "list,form",
            "res_id": self.id,
            "target": "current",
        }
