from odoo import models, fields, api, _


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Examen de Autoescuela'

    name = fields.Char(
        string='Código del Examen',
        default=lambda self: _('Autogenerado'),
        copy=False,
        readonly=True
    )

    fecha = fields.Date(
        string='Fecha del examen'
    )

    autoescuela_ids = fields.Many2many(
        'autoescuela.autoescuela',
        'autoescuela_examen_rel',
        'examen_id',
        'autoescuela_id',
        string='Autoescuelas'
    )

    alumno_id = fields.Many2one(
        'autoescuela.alumno',
        string='Alumno',
        required=True
    )

    moneda_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        default=lambda self: self.env.ref('base.EUR')
    )

    precio = fields.Monetary(
        string='Precio',
        currency_field='moneda_id'
    )

    clases = fields.Integer(
        string='Número de clases'
    )

    carnet = fields.Char(
        string='Carnet',
        help='Valores recomendados: AM, A1, A2, A, B, C, D y E.'
    )

    aprobado = fields.Boolean(
        string='Aprobado'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Autogenerado')) == _('Autogenerado'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'autoescuela.examen'
                ) or _('Nuevo')

        return super().create(vals_list)

    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        for examen in self:
            examen.display_name = (
                f"Código Examen: {examen.name} - "
                f"Carnet: {examen.carnet or ''}"
            )

    