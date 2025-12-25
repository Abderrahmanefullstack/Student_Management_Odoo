{
    'name': "student_management",
    'summary': "Gestion des étudiants et inscriptions",
    'version': '0.1',
    'author': "My Company",
    'category': 'Education',
    
    # AJOUT de 'contacts' ici car vous héritez de res.partner
    'depends': ['base', 'website', 'contacts'],

    'data': [
        'security/ir.model.access.csv',
        # 'views/views.xml',  <-- COMMENTEZ ou SUPPRIMEZ cette ligne si le fichier est vide ou contient des erreurs
        'views/student_views.xml',
        'views/filiere_views.xml',
        'views/inscription_views.xml',
        'views/menu_views.xml', # Assurez-vous que les menus sont chargés APRES les actions
        'views/templates.xml',
        'views/website_templates.xml',
    ],
    'installable': True,
    'application': True,
}