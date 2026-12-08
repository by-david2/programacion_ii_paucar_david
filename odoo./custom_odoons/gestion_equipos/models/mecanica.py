from odoo import fields, models


class Mecanica(models.Model):
    _name = 'equipo.mecanica'
    _description = 'Mecanico del taller'

    name = fields.Char(string='Nombre', required=True)
    cedula = fields.Char(string='Cedula')
    especialidad = fields.Selection([
        ('motor', 'Motor'),
        ('frenos', 'Frenos'),
        ('electricidad', 'Electricidad'),
        ('transmision', 'Transmision'),
        ('general', 'General'),
        ('otro', 'Otro'),
    ], string='Especialidad', default='general')
    telefono = fields.Char(string='Telefono')
    correo = fields.Char(string='Correo electronico')
    estado = fields.Selection([
        ('activo', 'Activo'),
        ('ocupado', 'Ocupado'),
        ('inactivo', 'Inactivo'),
    ], string='Estado', default='activo')