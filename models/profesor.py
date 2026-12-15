from odoo import models, fields, api
from dateutil.relativedelta import relativedelta


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Profesor de Autoescuela'

    name = fields.Char(
        string='Nombre y apellidos',
        required=True
    )

    dni = fields.Char(
        string='DNI',
        required=True
    )

    coche = fields.Char(
        string='Coche del profesor'
    )

    matricula = fields.Char(
        string='Matrícula del coche'
    )

    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )

    incorporacion = fields.Date(
        string='Fecha de incorporación'
    )

    antiguedad = fields.Integer(
        string='Antigüedad',
        compute='_compute_antiguedad'
    )

    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'profesor_id',
        string='Alumnos del profesor'
    )

    _sql_constraints = [
        (
            'unique_dni',
            'UNIQUE(dni)',
            'El DNI del profesor ya existe. Debe ser único.'
        ),
    ]

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        for profesor in self:
            if profesor.incorporacion:
                diferencia = relativedelta(
                    fields.Date.today(),
                    profesor.incorporacion
                )
                profesor.antiguedad = diferencia.years
            else:
                profesor.antiguedad = 0

    