from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    # ─────────────────── Identificación ───────────────────
    brand_id = fields.Many2one("product.brand", string="Marca", index=True)
    sku = fields.Char("SKU", index=True, copy=False,
                      help="Código SKU comercial del producto, independiente de la Referencia "
                           "interna (default_code) de Odoo.")
    mpn = fields.Char("Código de fabricante (MPN)",
                      help="Manufacturer Part Number / N° de catálogo del fabricante.")
    model_name = fields.Char("Modelo")
    manufacturer = fields.Char("Fabricante", help="Si difiere de la marca comercial.")

    # ─────────────────── Especificaciones (líneas) ───────────────────
    spec_ids = fields.One2many("product.spec", "product_tmpl_id",
                              string="Especificaciones técnicas", copy=True)
    spec_count = fields.Integer(compute="_compute_spec_count")

    # ─────────────────── Dimensiones estructuradas ───────────────────
    length = fields.Float("Largo")
    width = fields.Float("Ancho")
    height = fields.Float("Alto")
    dim_uom = fields.Char("Unidad dimensional", default="mm")

    # ─────────────────── Uso, conservación y garantía ───────────────────
    usage_instructions = fields.Html("Modo de empleo / Instrucciones")
    storage_conditions = fields.Char("Condiciones de conservación / almacenamiento")
    warranty_months = fields.Integer("Garantía (meses)")
    warranty_text = fields.Char("Detalle de garantía / soporte")

    # ─────────────────── Cumplimiento regulatorio ───────────────────
    regulatory_number = fields.Char("Registro sanitario / oficial",
                                    help="R.S.A, R.S.C, R.S.P, R.D.M, R.S. SAG, etc. (ISP/SAG/MINSAL).")
    certifications = fields.Char("Certificaciones", help="Ej. Certificación SEC, CE, sello de calidad.")
    norm_references = fields.Char("Normas aplicables", help="Ej. NCh 2020, ISO 9001, ASTM D-XX.")

    # ─────────────────── Seguridad (SGA / manejo) ───────────────────
    hazard_class = fields.Char("Clase de peligro / SGA")
    warning_text = fields.Text("Advertencias y precauciones")
    sds_url = fields.Char("Ficha de seguridad (HDS/SDS)", help="URL de la hoja de datos de seguridad.")

    # ─────────────────── Alimentario ───────────────────
    ingredients = fields.Text("Ingredientes", help="En orden descendente de proporción (DS 977).")
    allergens = fields.Char("Alérgenos")

    # ─────────────────── Envase / Ley REP (20.920) ───────────────────
    packaging_material = fields.Char("Material de embalaje")
    recyclable = fields.Boolean("Reciclable")
    recycled_content = fields.Float("% material reciclado")

    @api.depends("spec_ids")
    def _compute_spec_count(self):
        for tmpl in self:
            tmpl.spec_count = len(tmpl.spec_ids)
