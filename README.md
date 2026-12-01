# Prepa Luminis — prepaluminis.online

Sitio estático (HTML + CSS + JS) que reemplaza al WordPress anterior.

## Estructura
- `public/` — el sitio que se publica (esto es lo que copia cPanel).
- `build.py` — generador de las páginas: encabezado, pie y contenido viven aquí. Si cambias textos, edita `build.py` y ejecuta `python3 build.py`; regenera los HTML dentro de `public/`.
- `.cpanel.yml` — instrucciones de despliegue para cPanel (Git Version Control).

## Flujo de trabajo
1. Haz los cambios y súbelos a GitHub (commit + push).
2. En cPanel → Git Version Control → Manage → Pull or Deploy → **Update from Remote** y luego **Deploy HEAD Commit**.
3. No edites archivos directamente en `public_html` con el Administrador de archivos: el siguiente Deploy los sobrescribe.

## Notas
- El botón y el formulario de contacto abren WhatsApp (+52 729 105 2818).
- `.htaccess` fuerza HTTPS y redirige (301) las URLs viejas de WordPress.


## Buscadores e IA
- Cada página tiene título, descripción, URL canónica, Open Graph y datos estructurados (schema.org: HighSchool, Course con costos, BreadcrumbList).
- `sitemap.xml` (con imágenes), `robots.txt` (permite buscadores y bots de IA) y `llms.txt` (resumen del sitio para asistentes de IA).
- Si cambias textos o precios en `build.py`, al regenerar se actualizan también el schema y `llms.txt`.
