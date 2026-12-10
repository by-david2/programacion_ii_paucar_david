from odoo import fields, models


class Repuesto(models.Model):
    _name = 'equipo.repuesto'
    _description = 'Repuestos del taller'

    name = fields.Char(string='Nombre del repuesto', required=True)
    codigo = fields.Char(string='Codigo')
    categoria = fields.Selection([
        ('motor', 'Motor'),
        ('frenos', 'Frenos'),
        ('electricidad', 'Electricidad'),
        ('transmision', 'Transmision'),
        ('suspension', 'Suspension'),
        ('otro', 'Otro'),
    ], string='Categoria', default='otro')

    descripcion = fields.Text(string='Descripcion')
    precio = fields.Float(string='Precio')
    cantidad = fields.Integer(string='Cantidad disponible', default=0)

    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('agotado', 'Agotado'),
    ], string='Estado', default='disponible')