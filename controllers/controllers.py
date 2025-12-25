from odoo import http
from odoo.http import request

class StudentWebsite(http.Controller):
    @http.route('/student', auth='public', website=True)
    def list_students(self, **kw):
        students = request.env['student.management'].sudo().search([])
        return request.render('student_management.student_list_template', {'students': students})

    @http.route(['/student/form', '/student/form/<model("student.management"):student>'], auth='public', website=True)
    def student_form(self, student=None, **kw):
        return request.render('student_management.student_form_template', {'student': student})

    @http.route('/student/save', type='http', auth='public', methods=['POST'], website=True, csrf=True)
    def student_save(self, **post):
        student_id = post.get('student_id')
        values = {
            'name': post.get('name'),
            'prenom': post.get('prenom'),
            'note_physique': float(post.get('note_physique') or 0),
            'note_maths': float(post.get('note_maths') or 0),
        }
        if student_id:
            request.env['student.management'].sudo().browse(int(student_id)).write(values)
        else:
            request.env['student.management'].sudo().create(values)
        return request.redirect('/student')

    @http.route('/student/delete/<model("student.management"):student>', auth='public', website=True)
    def student_delete(self, student):
        student.sudo().unlink()
        return request.redirect('/student')