{
    'name': 'Autoescuela',
    'version': '1.0',
    'summary': 'Gestión de una autoescuela',
    'description': 'Módulo para gestionar autoescuelas, profesores, alumnos y exámenes.',
    'category': 'Services',
    'author': 'Grupo DAM',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'data/autoescuela_sequence.xml',

    'views/autoescuela_alumno_view.xml',
    'views/autoescuela_autoescuela_view.xml',
    'views/autoescuela_examen_view.xml',
    'views/autoescuela_profesor_view.xml',
    'views/autoescuela_menus.xml',
    ],
    'installable': True,
    'application': True,
}

