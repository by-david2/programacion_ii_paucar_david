from odoo import fields, models


class Cliente(models.Model):
    _name = 'equipo.cliente'
    _description = 'Cliente del taller'

    name = fields.Char(string='Nombre completo', required=True)
    cedula = fields.Char(string='Cedula')
    telefono = fields.Char(string='Telefono')
    correo = fields.Char(string='Correo electronico')
    direccion = fields.Char(string='Direccion')
    estado = fields.Selection([
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
    ], string='Estado', default='activo')