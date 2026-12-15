from odoo import models, fields


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'

    name = fields.Char(
        string='Nombre',
        required=True
    )

    domicilio = fields.Char(
        string='Domicilio'
    )

    localidad = fields.Char(
        string='Localidad'
    )

    provincia = fields.Char(
        string='Provincia'
    )

    examen_ids = fields.Many2many(
        'autoescuela.examen',
        'autoescuela_examen_rel',
        'autoescuela_id',
        'examen_id',
        string='Exámenes'
    )

    profesor_ids = fields.One2many(
        'autoescuela.profesor',
        'autoescuela_id',
        string='Profesores'
    )

    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'autoescuela_id',
        string='Alumnos'
    )

    contacto = fields.Char(
        string='Teléfono de contacto'
    )