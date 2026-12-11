from odoo import models, fields, api
from datetime import date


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

    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matrícula del coche')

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
        string='Alumnos'
    )

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        hoy = date.today()
        for profesor in self:
            if profesor.incorporacion:
                fecha = profesor.incorporacion
                años = hoy.year - fecha.year
                if (hoy.month, hoy.day) < (fecha.month, fecha.day):
                    años -= 1
                profesor.antiguedad = max(0, años)
            else:
                profesor.antiguedad = 0