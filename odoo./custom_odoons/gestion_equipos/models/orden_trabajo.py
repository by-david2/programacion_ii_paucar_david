from odoo import fields, models


class OrdenTrabajo(models.Model):
    _name = 'equipo.orden.trabajo'
    _description = 'Orden de trabajo del taller'

    name = fields.Char(string='Numero de orden', required=True)

    cliente_id = fields.Many2one(
        'equipo.cliente',
        string='Cliente',
        required=True
    )

    vehiculo_id = fields.Many2one(
        'equipo.vehiculo',
        string='Vehiculo',
        required=True
    )

    mecanico_id = fields.Many2one(
        'equipo.mecanica',
        string='Mecanico'
    )

    fecha_ingreso = fields.Date(
        string='Fecha de ingreso',
        default=fields.Date.today
    )

    fecha_entrega = fields.Date(string='Fecha de entrega')

    descripcion = fields.Text(string='Descripcion del problema')

    costo = fields.Float(string='Costo de reparacion')

    estado = fields.Selection([
        ('pendiente', 'Pendiente'),
        ('proceso', 'En proceso'),
        ('finalizado', 'Finalizado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ], string='Estado', default='pendiente')