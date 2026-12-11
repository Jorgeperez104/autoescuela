from odoo import models, fields


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'

    _name = fields.Char(
        string = 'Nombre',
        required = True
    )

    domicilio = fields.Char(
        string = 'Domicilio'
    )

    localidad = fields.Char(
        string = 'Localidad'
    )

    provincia = fields.Char(
        string = 'Provincia'
    )

    contacto = fields.Char(
        string = 'Telefono de contacto'
    )

    profesor_ids = fields.One2many(
        'autoescuela.profesor',
        'autoescuela_id',
        string = 'Profesores'
    )

    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'autooescuela_id',
        string = 'Alumnos'
    )

    examen_ids = fields.Many2many(
        'autoescuela.examen',
        'autoescuela_examen_rel',
        'autoescuela_id',
        'examen_id',
        string = 'Exámenes'
    )