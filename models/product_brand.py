from odoo import fields, models


class ProductBrand(models.Model):
    _name = "product.brand"
    _description = "Marca de producto"
    _order = "name"

    name = fields.Char("Nombre", required=True, translate=True)
    logo = fields.Image("Logo", max_width=1024, max_height=1024)
    description = fields.Text("Descripción de la empresa",
                             help="Reseña de la marca / empresa fabricante. Se muestra en la ficha técnica.")
    website = fields.Char("Sitio web")
    active = fields.Boolean("Activo", default=True)
    product_count = fields.Integer("Productos", compute="_compute_product_count")

    def _compute_product_count(self):
        for brand in self:
            brand.product_count = self.env["product.template"].search_count([("brand_id", "=", brand.id)])
