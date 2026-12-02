from odoo import fields, models


class Mecanica(models.Model):
    _name = 'equipo.mecanica'
    _description = 'Mecánico del taller'

    name = fields.Char(string='Nombre', required=True)
    cedula = fields.Char(string='Cédula')
    especialidad = fields.Selection([
        ('motor', 'Motor'),
        ('frenos', 'Frenos'),
        ('electricidad', 'Electricidad'),
        ('transmision', 'Transmisión'),
        ('general', 'General'),
        ('otro', 'Otro'),
    ], string='Especialidad', default='general')
    telefono = fields.Char(string='Teléfono')
    correo = fields.Char(string='Correo electrónico')
    estado = fields.Selection([
        ('activo', 'Activo'),
        ('ocupado', 'Ocupado'),
        ('inactivo', 'Inactivo'),
    ], string='Estado', default='activo')