# models/Marca.py
from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.prestamos.marcas'
    _description = 'Marca de Equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Codigo de Marca')
    descripcion = fields.Char(string='Descripcion de la Marca')
    