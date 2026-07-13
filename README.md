# Simplefy · Ficha Técnica de Producto

Base **controlada** para la herramienta de Ficha Técnica de Jarvis. Agrega a `product.template`:

| Qué | Modelo / campo | Dónde se ve |
|-----|----------------|-------------|
| **Marca** (con logo + reseña de la empresa) | `product.brand` → `brand_id` | Junto a *Categoría* + menú **Inventario › Marcas** |
| **SKU** propio (≠ Referencia interna) | `sku` (Char) | Junto a *Categoría* |
| **Especificaciones técnicas** por líneas | `product.spec` → `spec_ids` | Pestaña *Especificaciones técnicas* del producto |

**Filosofía:** base mínima. Cada producto lleva SOLO sus specs (grupo · característica · valor · unidad),
sin explosión de campos. Para campos verdaderamente globales, Odoo Studio (`x_*`) sigue disponible y la
ficha también los lee.

Compatible **Odoo 18 / 19** (vistas con `<list>`, anclas estables `categ_id` y `//notebook`, sin `attrs`).

---

## Instalación

1. **Copiar** la carpeta `simplefy_ficha_producto/` al *addons path* de la instancia Odoo
   (junto a los otros `simplefy_*`).
2. **Reiniciar** el servicio Odoo (o en Odoo.sh: push al repo → build).
3. Activar **modo desarrollador** → **Aplicaciones** → *Actualizar lista de aplicaciones*.
4. Buscar **«Ficha Técnica»** e **Instalar**.

> ⚠️ **Odoo Online (SaaS):** una instancia `dbname.odoo.com` de SaaS **no** permite instalar módulos
> de código; solo Studio. Este módulo va en **Odoo.sh** o **on-premise** (y es el que se instala en cada
> **Jarvis Edge** del cliente). En SaaS puro, el fallback sigue siendo campos `x_` por Studio.

---

## Después de instalar (opcional, lo puede hacer Jarvis)

El catálogo actual ya trae `x_marca` (texto) y usa `default_code` como código. Para aprovechar el módulo:

1. **Crear las marcas** a partir de los `x_marca` distintos (INGCO, WADFOW, GEDORE, TEKBOND…) — con su
   logo y reseña. (Menú *Inventario › Marcas*, o Jarvis vía `cliente_odoo`.)
2. **Asignar `brand_id`** en cada producto según su `x_marca`.
3. **Poblar `sku`** (si querés un SKU comercial distinto del `default_code`).
4. **Cargar las especificaciones** (`spec_ids`) — Jarvis puede extraerlas del PDF/ficha del fabricante al
   ingerir (motor `ingesta`) y escribirlas como líneas.

La herramienta **`ficha_tecnica`** ya lee `brand_id`, `sku` y `spec_ids` de forma **defensiva**: funciona
con o sin el módulo instalado; en cuanto exista, la sección *Especificaciones* sale como tabla agrupada y
la marca/SKU se toman de los campos nuevos.

---

## Modelos

- **`product.brand`**: `name`, `logo`, `description` (reseña empresa), `website`, `active`, `product_count`.
- **`product.spec`**: `product_tmpl_id`, `sequence`, `section` (grupo), `name`, `value`, `unit`.
- **`product.template`** (extendido), agrupado por sección estándar de ficha técnica:
  - *Identificación*: `brand_id`, `sku`, `mpn`, `model_name`, `manufacturer`
  - *Especificaciones*: `spec_ids` (líneas), `spec_count`
  - *Dimensiones*: `length`, `width`, `height`, `dim_uom`
  - *Uso y garantía*: `usage_instructions`, `storage_conditions`, `warranty_months`, `warranty_text`
  - *Cumplimiento*: `regulatory_number`, `certifications`, `norm_references`
  - *Seguridad*: `hazard_class`, `warning_text`, `sds_url`
  - *Alimentario*: `ingredients`, `allergens`
  - *Envase (REP)*: `packaging_material`, `recyclable`, `recycled_content`

Estos campos son de un solo valor (buscables, reportables, regulatorios). Lo tabular/variable va en
`product.spec` (líneas). La tool `ficha_tecnica` lee todo y lo ordena según el estándar de secciones.

## Vía de despliegue

Este módulo se publica como **repo propio** (`simpledigitalCL/simplefy_ficha_producto`) vía el
write-path de git (servicio `ops`, acción `repo_push`) y se agrega como **submódulo** en el repo de
Odoo.sh, que lo instala en el build.
