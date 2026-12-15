# -*- coding: utf-8 -*-
{
    'name': "Autoescuela",

    'summary': "Gestión de auroescuelas, profesores, alumnos y examenes",

    'description': """
Aplicación para la gestión de una autoescuela
    """,

    'author': "Equipo DAM",
    
    'category': 'Services',
    'version': '1.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'data/autoescuela_sequence.xml',
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'views/autoescuela_menus.xml',
        'views/autoescuela_autoescuela_view',
        'views/autoescuela_profesor_view',
        'views/autoescuela_alumno_view',
        'views/autoescuela_examen_view',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}

