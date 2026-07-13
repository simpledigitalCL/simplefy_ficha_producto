{
    "name": "Simplefy · Ficha Técnica de Producto",
    "version": "19.0.1.0.0",
    "summary": "Marca (con logo y reseña), SKU/MPN/modelo, especificaciones por líneas y un set "
               "estándar de campos de ficha técnica (cumplimiento regulatorio, seguridad SGA, "
               "alimentario, envase REP, garantía, dimensiones, modo de empleo) para product.template. "
               "Base controlada, multi-rubro; el resto se suma con líneas de spec o Studio.",
    "description": """
Simplefy · Ficha Técnica de Producto
====================================

Agrega a ``product.template``, como base CONTROLADA para la herramienta de Ficha Técnica:

- **Marca** (``product.brand``): modelo propio administrable como las categorías, con
  **logo** y **descripción/reseña de la empresa**. Campo ``brand_id`` en el producto.
- **SKU** (``sku``): código comercial propio, independiente de la *Referencia interna*
  (``default_code``) de Odoo.
- **Especificaciones técnicas** (``product.spec``): líneas por producto
  (grupo · característica · valor · unidad · orden) en una pestaña del formulario.
  Sector-agnóstico y sin explosión de campos: cada producto lleva SOLO sus specs, y la
  Ficha Técnica las arma como tabla profesional agrupada.

Filosofía: base mínima y controlada. Lo específico de cada rubro se agrega como líneas de
spec (o, para campos verdaderamente globales, con Odoo Studio como ``x_*`` — la Ficha
Técnica también los lee).

Compatible Odoo 18 / 19 (vistas con ``<list>``, sin ``attrs``/``states``).
""",
    "author": "Simpledigital",
    "website": "https://simpledigital.cl",
    "category": "Inventory/Product",
    "license": "LGPL-3",
    "depends": ["product", "stock"],
    "data": [
        "security/ir.model.access.csv",
        "views/product_brand_views.xml",
        "views/product_template_views.xml",
    ],
    "installable": True,
    "application": False,
}
