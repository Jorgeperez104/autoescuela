from odoo import models, fields


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Alumno de Autoescuela'

    name = fields.Char(
        string='Nombre y apellidos',
        required=True
    )

    dni = fields.Char(
        string='DNI',
        required=True
    )

    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )

    profesor_id = fields.Many2one(
        'autoescuela.profesor',
        string='Profesor'
    )

    examen_ids = fields.One2many(
        'autoescuela.examen',
        'alumno_id',
        string='Exámenes'
    )

    domicilio = fields.Char(
        string='Domicilio'
    )

    matricula = fields.Char(
        string='Número de matrícula'
    )

    _sql_constraints = [
        (
            'unique_matricula',
            'UNIQUE(matricula)',
            'El número de matrícula ya existe. Debe ser único.'
        ),
    ]