from odoo import fields, models


class Vehiculo(models.Model):
    _name = 'equipo.vehiculo'
    _description = 'Vehiculo del cliente'

    name = fields.Char(string='Marca y modelo', required=True)
    placa = fields.Char(string='Placa', required=True)
    color = fields.Char(string='Color')
    anio = fields.Integer(string='Anio')
    tipo = fields.Selection([
        ('automovil', 'Automovil'),
        ('camioneta', 'Camioneta'),
        ('motocicleta', 'Motocicleta'),
        ('camion', 'Camion'),
        ('otro', 'Otro'),
    ], string='Tipo de vehiculo', default='automovil')

    cliente_id = fields.Many2one(
        'equipo.cliente',
        string='Cliente',
        required=True
    )

    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('reparacion', 'En reparacion'),
        ('entregado', 'Entregado'),
    ], string='Estado', default='disponible')