from odoo import fields, models


class ProductSpec(models.Model):
    _name = "product.spec"
    _description = "Especificación técnica de producto"
    _order = "product_tmpl_id, sequence, id"

    product_tmpl_id = fields.Many2one("product.template", string="Producto",
                                     required=True, ondelete="cascade", index=True)
    sequence = fields.Integer("Secuencia", default=10)
    section = fields.Char("Grupo",
                         help="Agrupa las specs en la ficha (ej. 'Motor', 'Batería', 'Dimensiones'). Opcional.")
    name = fields.Char("Característica", required=True, translate=True)
    value = fields.Char("Valor", required=True)
    unit = fields.Char("Unidad", help="Ej. Nm, V, mm, kg. Opcional.")
