#!/usr/bin/env python3
"""Genera las páginas HTML estáticas de Prepa Luminis (header/footer compartidos)."""
import os, json

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
DOMINIO = "https://prepaluminis.online"
WA = "527291052818"
DIRECCION = "Av. Ignacio Comonfort 400, Delegación Sta Ana Tlapaltitlán, 50160 Toluca de Lerdo, Méx."
MAPA = "https://www.google.com/maps?q=Av.+Ignacio+Comonfort+400,+Sta+Ana+Tlapaltitl%C3%A1n,+50160+Toluca+de+Lerdo,+M%C3%A9x.&output=embed"

MENU = [
    ("inicio", "Inicio", "/"),
    ("prepa", "Prepa Luminis", "/prepa-luminis/", [("Fundación", "/fundacion/")]),
    ("plan", "Planes de estudio", "/plan-de-estudios/"),
    ("galeria", "Galería", "/galeria/"),
    ("contacto", "Contacto", "/contacto/"),
]

def nav(activo):
    items = []
    for it in MENU:
        clave, txt, url = it[:3]
        cls = ' class="activo"' if clave == activo else ""
        if len(it) > 3:
            sub = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in it[3])
            items.append(f'<li{cls}><a href="{url}">{txt}<i class="fas fa-caret-down flecha"></i></a><ul class="submenu">{sub}</ul></li>')
        else:
            items.append(f'<li{cls}><a href="{url}">{txt}</a></li>')
    return "".join(items)

ESCUELA_ID = DOMINIO + "/#escuela"
OG_IMG = {"/": "banner-1.jpg", "/prepa-luminis/": "fachada-prepa-luminis.jpg", "/fundacion/": "Miss-Mary-crop.jpg",
          "/plan-de-estudios/": "alumnas-estudiando.jpg", "/galeria/": "alumnos-selfie.jpg", "/contacto/": "alumnos-platicando.jpg"}
MIGAS = {"/prepa-luminis/": [("Prepa Luminis", "/prepa-luminis/")],
         "/fundacion/": [("Prepa Luminis", "/prepa-luminis/"), ("Fundación", "/fundacion/")],
         "/plan-de-estudios/": [("Planes de estudio", "/plan-de-estudios/")],
         "/galeria/": [("Galería", "/galeria/")], "/contacto/": [("Contacto", "/contacto/")]}

def schema(titulo, desc, ruta):
    url = DOMINIO + ruta
    escuela = {
        "@type": ["HighSchool", "EducationalOrganization"], "@id": ESCUELA_ID,
        "name": "Preparatoria Luminis", "alternateName": ["Prepa Luminis", "Luminis"],
        "slogan": "Ideas brillantes en educación",
        "description": "Preparatoria en Toluca con plan de seis semestres que incluye la carrera técnica en Informática Administrativa, certificación en inglés y formación socioemocional.",
        "url": DOMINIO + "/", "logo": DOMINIO + "/assets/img/logo.png", "image": DOMINIO + "/assets/img/fachada-prepa-luminis.jpg",
        "telephone": ["+52 722 211 1893", "+52 722 208 4700", "+52 722 319 3900"], "email": "informes@luminis.edu.mx",
        "foundingDate": "1996", "founder": {"@type": "Person", "name": "Mary Morales", "jobTitle": "Fundadora"},
        "address": {"@type": "PostalAddress", "streetAddress": "Av. Ignacio Comonfort 400, Delegación Sta Ana Tlapaltitlán",
                    "postalCode": "50160", "addressLocality": "Toluca de Lerdo", "addressRegion": "Estado de México", "addressCountry": "MX"},
        "areaServed": ["Toluca", "Metepec", "Valle de Toluca"],
        "contactPoint": {"@type": "ContactPoint", "contactType": "admisiones", "telephone": "+52 729 105 2818",
                         "email": "informes@luminis.edu.mx", "availableLanguage": "es"},
        "sameAs": ["https://www.facebook.com/Luminis.edu", "https://www.instagram.com/c.e.luminis/", "https://x.com/LuminisEdu",
                   "https://www.skolar.mx/escuela/prepa-luminis-toluca", "https://luminis.edu.mx/"],
    }
    pagina = {"@type": "ContactPage" if ruta == "/contacto/" else ("AboutPage" if ruta in ("/prepa-luminis/", "/fundacion/") else "WebPage"),
              "@id": url + "#pagina", "url": url, "name": titulo, "description": desc, "inLanguage": "es-MX",
              "isPartOf": {"@id": DOMINIO + "/#sitio"}, "about": {"@id": ESCUELA_ID},
              "primaryImageOfPage": DOMINIO + "/assets/img/" + OG_IMG.get(ruta, "banner-1.jpg")}
    graph = [escuela, {"@type": "WebSite", "@id": DOMINIO + "/#sitio", "url": DOMINIO + "/", "name": "Prepa Luminis",
                       "inLanguage": "es-MX", "publisher": {"@id": ESCUELA_ID}}, pagina]
    if ruta in MIGAS:
        items = [("Inicio", "/")] + MIGAS[ruta]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": DOMINIO + u} for i, (n, u) in enumerate(items, 1)]})
    if ruta in ("/", "/plan-de-estudios/"):
        graph.append({"@type": "Course", "@id": DOMINIO + "/plan-de-estudios/#curso",
            "name": "Bachillerato Prepa Luminis con carrera técnica en Informática Administrativa",
            "description": "Plan educativo de tres años escolarizados, divididos en seis semestres. Al término del bachillerato también se concluye la carrera Técnica en Informática Administrativa, junto con la certificación en el idioma inglés y formación humana.",
            "provider": {"@id": ESCUELA_ID}, "inLanguage": "es", "educationalLevel": "Bachillerato",
            "educationalCredentialAwarded": "Bachillerato y Técnico en Informática Administrativa",
            "timeRequired": "P3Y", "url": DOMINIO + "/plan-de-estudios/",
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Presencial", "courseWorkload": "Seis semestres",
                                  "location": {"@id": ESCUELA_ID}},
            "offers": [
                {"@type": "Offer", "category": "Inscripción", "price": "7000", "priceCurrency": "MXN"},
                {"@type": "Offer", "category": "Reinscripción", "price": "6100", "priceCurrency": "MXN"},
                {"@type": "Offer", "category": "Colegiatura mensual (6 mensualidades por semestre)", "price": "4100", "priceCurrency": "MXN"}]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

def head(titulo, desc, ruta):
    url = DOMINIO + ruta
    img = DOMINIO + "/assets/img/" + OG_IMG.get(ruta, "banner-1.jpg")
    pre = '<link rel="preload" as="image" href="/assets/img/banner-1.jpg">\n' if ruta == "/" else '<link rel="preload" as="image" href="/assets/img/header-banner.jpg">\n'
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es-MX" href="{url}">
<meta name="geo.region" content="MX-MEX">
<meta name="geo.placename" content="Toluca de Lerdo">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="Prepa Luminis">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@LuminisEdu">
<meta name="twitter:title" content="{titulo}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#25519f">
<link rel="icon" href="/assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/favicon.png">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
{pre}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&family=Nunito+Sans:wght@300;400;600;700;800&family=Roboto:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/fontawesome.min.css">
<link rel="stylesheet" href="/assets/css/flaticon.css">
<link rel="stylesheet" href="/assets/css/estilos.css">
<script type="application/ld+json">{schema(titulo, desc, ruta)}</script>
</head>
<body>
"""

def header(activo):
    return f"""<div class="topbar">
  <div class="contenedor">
    <ul class="redes">
      <li><a href="https://x.com/LuminisEdu" target="_blank" rel="noopener" aria-label="X"><svg class="ico-x" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a></li>
      <li><a href="https://www.facebook.com/Luminis.edu" target="_blank" rel="noopener" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a></li>
      <li><a href="https://www.instagram.com/c.e.luminis/" target="_blank" rel="noopener" aria-label="Instagram"><i class="fab fa-instagram"></i></a></li>
    </ul>
    <ul class="datos">
      <li><i class="fas fa-phone-alt"></i><a href="tel:+527222111893">722 211 1893 / 722 208 4700</a></li>
      <li><i class="fas fa-envelope"></i><a href="mailto:informes@luminis.edu.mx">informes@luminis.edu.mx</a></li>
    </ul>
  </div>
</div>
<header class="header" id="header">
  <div class="contenedor">
    <a href="/" class="logo"><img src="/assets/img/logo.png" alt="Preparatoria Luminis" width="145" height="64"></a>
    <nav aria-label="Menú principal"><ul class="menu" id="menu">{nav(activo)}</ul></nav>
    <button class="btn-menu" id="btn-menu" aria-label="Abrir menú"><i class="fas fa-bars"></i></button>
  </div>
</header>
<main>
"""

FOOTER = f"""</main>
<footer class="footer">
  <div class="contenedor">
    <img class="logo-blanco" src="/assets/img/logo-blanco.png" alt="Preparatoria Luminis" width="200" height="89">
    <ul class="redes">
      <li><a class="tw" href="https://x.com/LuminisEdu" target="_blank" rel="noopener" aria-label="X"><svg class="ico-x" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a></li>
      <li><a class="fb" href="https://www.facebook.com/Luminis.edu" target="_blank" rel="noopener" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a></li>
      <li><a class="ig" href="https://www.instagram.com/c.e.luminis/" target="_blank" rel="noopener" aria-label="Instagram"><i class="fab fa-instagram"></i></a></li>
    </ul>
    <div class="datos">
      <div><i class="flaticon-world-globe"></i><address style="font-style:normal"><p>{DIRECCION}</p></address><small>Dirección</small></div>
      <div><i class="flaticon-envelope"></i><p><a href="mailto:informes@luminis.edu.mx">informes@luminis.edu.mx</a></p><small>Correo</small></div>
      <div><i class="flaticon-phone-1"></i><p>722 211 1893 / 722 208 4700 / 722 319 3900</p><small>Teléfonos</small></div>
    </div>
    <a class="boton" href="https://luminis.edu.mx/" target="_blank" rel="noopener">¿Te gustaría saber de Luminis Educación Básica?</a>
    <p class="copy">Copyright © <span id="anio">2023</span>. Preparatoria Luminis. Ideas Brillantes en Educación<br>Encuéntranos en <a href="https://www.skolar.mx/escuela/prepa-luminis-toluca" target="_blank" rel="noopener">skolar.mx</a></p>
  </div>
</footer>
<a class="whatsapp" href="https://wa.me/{WA}?text=Hola%2C%20me%20gustar%C3%ADa%20recibir%20informes%20de%20Prepa%20Luminis" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><i class="fab fa-whatsapp"></i></a>
<a class="subir" id="subir" href="#" aria-label="Volver arriba"><i class="fas fa-arrow-up"></i></a>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true">
  <button class="cerrar" aria-label="Cerrar">&times;</button>
  <button class="nav prev" aria-label="Anterior"><i class="fas fa-chevron-left"></i></button>
  <div class="lb-contenido"></div>
  <button class="nav next" aria-label="Siguiente"><i class="fas fa-chevron-right"></i></button>
</div>
<script src="/assets/js/sitio.js" defer></script>
</body>
</html>
"""

def cabecera(titulo, migas):
    m = '<a href="/">Inicio</a>'
    for t, u in migas:
        m += '<span class="sep">/</span>' + (f'<a href="{u}">{t}</a>' if u else f"<span>{t}</span>")
    return f"""<section class="cabecera"><div class="contenedor"><h1>{titulo}</h1><nav class="migas" aria-label="Ruta">{m}</nav></div></section>
"""

def heading(sub, titulo, extra_sub="", extra_tit="", tag="h2"):
    return f'<span class="subtitulo {extra_sub}">{sub}</span><{tag} class="titulo {extra_tit}">{titulo}</{tag}>'

# ---------------- Bloques compartidos ----------------
PARAESC = ["Paraescolares", "-Habilidades Socioemocionales", "-Apreciación y expresión artística",
           "-Estrategias para el aprendizaje", "-Taller deportivo", "-Taller artístico"]
SEMESTRES = [
    ["Ingles y Conversatorio I", "Matemáticas I", "Expresión oral y escrita I", "Química I", "Intro a la Informática Y Admon", "Desarrollo físico y salud"],
    ["Ingles y Conversatorio II", "Matemáticas II", "Expresión oral y escrita II", "Química II", "Biología", "Informática Y Administración", "Desarrollo físico y salud"],
    ["Ingles y Conversatorio III", "Matemáticas III", "Métodos de Investigación I", "Física I", "Informática Y Administración II", "Educación Financiera", "Contabilidad I", "Derecho I", "Desarrollo Físico y Salud"],
    ["Ingles y Conversatorio IV", "Matemáticas IV", "Métodos de Investigación II", "Física II", "Informática Y Admon III", 'Educación Financiera "Desarrollo Motivacional"', "Contabilidad II", "Derecho II", "Introducción a las Ciencias Sociales", "Desarrollo Físico y Salud"],
    ["Ingles y Conversatorio V", "Matemáticas V", "ECONOMÍA", "Filosofía", "Finanzas", "Informática Y Admon IV", "Historia de México", "Desarrollo Organizacional", "Lenguaje de Programación", "Desarrollo Físico y Salud"],
    ["Ingles y Conversatorio VI", "Admon de Redes", "Auditoría Administrativa", "Estructura Socioeconómica de México", "Informática y Admon V", "Mercadotecnia", "Psicología", "Desarrollo Físico y Salud", "Desarrollo Físico y Salud"],
]

def plan_estudios(tag="h2"):
    cajas = ""
    for i, mats in enumerate(SEMESTRES, 1):
        lis = "".join(f"<li>{m}</li>" for m in mats + PARAESC)
        cajas += f'<div class="semestre aparece"><span class="num">0{i}</span><h3>SEMESTRE</h3><ul>{lis}</ul><span class="esquina"><i class="flaticon-tablet"></i></span></div>'
    return f"""<section class="plan" id="plan"><div class="contenedor centro">
{heading("Porqué elegir Prepa Luminis", "Diseñamos tu educación <br>PLAN DE ESTUDIOS", "oro", "blanco", tag)}
<div class="semestres">{cajas}</div></div></section>
"""

HABILIDADES = """<section class="habilidades"><div class="contenedor"><img src="/assets/img/HABILIDADES-PREPA-LUMINIS.png" alt="Habilidades a desarrollar con nosotros: comprensión de la diversidad, educación socioemocional, pensamiento crítico, liderazgo y comunicación, toma de decisiones, estrategia de negocios, innovación tecnológica y creatividad" loading="lazy"></div></section>
"""

CTA = """<div class="cta-envoltura"><div class="cta aparece"><h3>Te esperamos</h3><a class="boton" href="/contacto/">Contáctanos</a></div></div>
"""

def inversion(examen, centrado=True):
    cls = "centro" if centrado else ""
    return f"""<section class="seccion fondo-gris" id="inversion"><div class="contenedor {cls}">
{heading("Elige el éxito", "INVERSIÓN")}
<p>Buscamos que las familias tengan excelencia académica y el mejor futuro para sus hijos, al mejor precio.</p>
<div class="precios">
  <div class="precio aparece"><span class="ico"><i class="flaticon-tablet"></i></span><h4>EXAMEN DE ADMISIÓN</h4><div class="monto"><sup>$</sup>{examen}</div><span class="periodo">ÚNICO</span>
    <ul><li>$ 1,200 VALORACIÓN PSICOPEDAGÓGICA</li><li>$ 500 SEGURO ESCOLAR SEMESTRAL</li></ul><a class="boton" href="/contacto/">Elige Prepa Luminis</a></div>
  <div class="precio aparece"><span class="ico"><i class="far fa-lightbulb"></i></span><h4>NUEVA PREPA LUMINIS</h4><div class="monto"><sup>$</sup>4100</div><span class="periodo">6 MENSUALIDADES X SEMESTRE</span>
    <ul><li>$ 6,100 REINSCRIPCIÓN</li><li>$ 7,000 INSCRIPCIÓN</li></ul><a class="boton" href="/contacto/">Elige Prepa Luminis</a></div>
</div></div></section>
"""

UBICACION = f"""<section class="seccion" id="ubicacion"><div class="contenedor">
<div class="centro">{heading("Muy cerca de ti", "UBICACIÓN")}</div>
<div class="ubicacion">
  <div class="mapa"><iframe src="{MAPA}" title="Mapa de Prepa Luminis" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  <div>
    <div class="dato"><i class="fas fa-map-pin"></i><div><h5>Dirección</h5><p>{DIRECCION}</p></div></div>
    <div class="dato"><i class="fas fa-phone-alt"></i><div><h5>Teléfonos</h5><p><a href="tel:+527222111893">722 2111893</a><br><a href="tel:+527222084700">722 2084700</a><br><a href="tel:+527223193900">722 3193900</a></p></div></div>
  </div>
</div></div></section>
"""

def video_btn(yt):
    return f'<button class="video-btn" data-video="{yt}"><span class="play"><i class="fas fa-play"></i></span>Video showcase</button>'

# ---------------- Páginas ----------------
INICIO = f"""<section class="hero"><div class="contenedor">
<h1><span>Nueva</span><span>Prepa Luminis</span></h1>
<a class="boton" href="/plan-de-estudios/">Plan de prepa</a>
</div></section>

<section class="seccion"><div class="contenedor intro">
  <div class="texto aparece">
    {heading("En Prepa luminis", "Aprendizaje <br>para toda la vida")}
    <p>Preparatoria Luminis se distingue por fomentar un desarrollo multidisciplinario, basado en tres ejes:<br>-Administración y negocios<br>-Comunicación y liderazgo<br>-Toma de decisiones y formación socioafectiva Donde tus capacidades y habilidades son las principales herramientas de un crecimiento personal y profesional, generando un ambiente idóneo para trazar un proyecto de vida dejando atrás el individualismo y juntos construir una mejora en la sociedad.</p>
    <div class="iconos-2">
      <div class="icono-box"><i class="flaticon-medal"></i><h4>Experiencia</h4><p>Tenemos más de 30 años dedicados y apasionados por la educación</p></div>
      <div class="icono-box"><i class="flaticon-gear"></i><h4>Mentorías</h4><p>Diseñamos un sistema de mentorías para estar cerca de cada estudiante</p></div>
    </div>
  </div>
  <div class="foto-boton aparece">
    <img src="/assets/img/alumnas-estudiando.jpg" alt="Alumnas de Prepa Luminis estudiando en el patio" loading="lazy">
    <a class="boton-flecha" href="/prepa-luminis/"><i class="flaticon-right-arrow-1"></i> Saber más</a>
  </div>
</div></section>

{HABILIDADES}
{plan_estudios()}
<section><div class="contenedor"><div class="destacados">
  <div class="destacado aparece" style="background-image:url(/assets/img/1-highlight.jpg)"><div class="cifra"><span class="contar" data-fin="25">0</span>+</div><h5>Años de Experiencia</h5><p>Desarrollando una familia LUMINIS, como una comunidad educativa con espacios idóneos para el desarrollo integral de sus alumnos.</p></div>
  <div class="destacado aparece" style="background-image:url(/assets/img/2-highlight.jpg)"><div class="cifra"><span class="contar" data-fin="7000">0</span>+</div><h5>Alumnos Felices</h5><p>En nuestros 3 niveles educativos previos, lo que garantiza que llevamos produciendo IDEAS BRILLANTES EN EDUCACIÓN como una manera de vida, para el desarrollo de la comunidad</p></div>
</div></div></section>

{CTA}
{inversion("1,300")}
{UBICACION}"""

NOSOTROS = f"""{cabecera("Nosotros", [("Prepa Luminis", None)])}
<section class="seccion presenta"><div class="contenedor">
  <div class="centro">{heading("te presentamos", "Preparatoria Luminis")}</div>
  <div class="tres-col">
    <div class="ejes izq">
      <div class="eje aparece"><i class="fas fa-microphone-alt"></i><h4>Comunicación y Liderazgo</h4><p>Nuestros alumnos tendrán estas habilidades que les permitirán obtener las mejores oportunidades</p></div>
      <div class="eje aparece"><i class="far fa-handshake"></i><h4>Formación socioafectiva</h4><p>Nos ocupamos totalmente de formar seres humanos que puedan brillar por sí mismos y servir a su comunidad</p></div>
    </div>
    <div class="foto-centro aparece"><img class="mascara" src="/assets/img/Fachada-cristal.jpg" alt="Fachada de cristal de Prepa Luminis" loading="lazy"></div>
    <div class="ejes der">
      <div class="eje aparece"><i class="fas fa-laptop-code"></i><h4>Administración y Negocios</h4><p>Como parte esencial de la formación de cualquier alumno</p></div>
      <div class="eje aparece"><i class="fas fa-user-check"></i><h4>Toma de Decisiones</h4><p>99% de las oportunidades son decisiones que nuestros alumnos podrán tomar rápida y efectivamente</p></div>
    </div>
  </div>
  <div class="dos-col arriba">
    <p>Preparatoria Luminis se distingue por fomentar un desarrollo multidisciplinario, basado en tres ejes: administración y negocios; comunicación y liderazgo; toma de decisiones y formación socioafectiva; donde tus capacidades y habilidades son las principales herramientas de un crecimiento personal y profesional, generando un ambiente idóneo para trazar un proyecto de vida dejando atrás el individualismo y juntos construir una mejora en la sociedad.</p>
    <p>Éste es el sello que caracteriza y distingue a Luminis, pues te permite ser brillante siendo tú mismo, y en el camino que emprendas para lograr tu propósito, te acompañaremos con un equipo de profesionales entusiastas en la educación con una profunda dedicación y amor por la enseñanza.</p>
  </div>
</div></section>

<section class="seccion"><div class="contenedor dos-col">
  <div class="aparece"><img class="mascara-2" src="/assets/img/fachada-prepa-luminis.jpg" alt="Fachada de la Preparatoria Luminis" loading="lazy"></div>
  <div class="aparece">
    {heading("Nuestras raíces", "Centro Educativo Luminis")}
    <p>Con casi 30 años en la educación, Luminis se ha consolidado como un Centro Educativo que promueve el desarrollo de habilidades que garantizan un aprendizaje <strong>relevante, global</strong> y <strong>significativo</strong> para cada uno de nuestros alumnos.</p>
    <p style="margin-top:20px">Apegados siempre a nuestra filosofía y con base en nuestros mismos principios, la Preparatoria Luminis establece la <strong>unión entre la vanguardia pedagógica y la formación humanista</strong>; generando así un Modelo Educativo donde las ciencias, las artes y el deporte se complementan con una <strong>educación socioemocional normada en valores</strong>, aprovechando la <strong>innovación tecnológica con un profundo respeto hacia nuestros semejantes y el entorno; privilegiando el respeto, la autonomía, el pensamiento libre, crítico e inclusivo.</strong></p>
    {video_btn("DZDYZ9nRHfU")}
  </div>
</div></section>

<section class="planteles">
  <div class="foto" style="background-image:url(/assets/img/luminis-ocoyoacac-9.jpg)" role="img" aria-label="Alberca de Luminis"></div>
  <div class="cont"><div class="cifra"><span class="contar" data-fin="4">0</span>+</div><h4>Planteles</h4><p>Somos el modelo pedagógico con más crecimiento en el valle de Toluca y Metepec</p></div>
  <div class="foto" style="background-image:url(/assets/img/luminis-mexicaltzingo-4.jpg)" role="img" aria-label="Instalaciones de Luminis"></div>
  <div class="cont" style="background:#fff"><div class="cifra"><span class="contar" data-fin="30">0</span>+</div><h4>Años de experiencia</h4><p>Como Centro Educativo que promueve el desarrollo de habilidades que garantizan un aprendizaje relevante, global y significativo</p></div>
</section>

{UBICACION}"""

FUNDACION = f"""{cabecera("Acerca de Luminis", [("Prepa Luminis", "/prepa-luminis/"), ("Fundación", None)])}
<section class="seccion"><div class="contenedor dos-col">
  <div class="aparece">
    {heading("con la guia", "De nuestra fundadora")}
    <p>LUMINIS, así le dio nombre a sus sueños.</p>
    <p style="margin-top:20px">Maestra normalista y entusiasta de la psicología educativa, Miss Mary Morales basó sus ideas en la creación de un Centro Educativo que respeta a los niños y su impresionante capacidad de aprender; además, convencida de que debía existir un espacio ideal para cada alumno independientemente de sus necesidades, es lo que finalmente da origen a este proyecto.</p>
    {video_btn("lfDZJqSrIuk")}
  </div>
  <div class="aparece"><img src="/assets/img/Miss-Mary-crop.jpg" alt="Miss Mary Morales, fundadora de Luminis" loading="lazy"></div>
</div></section>

<section class="mision"><div class="contenedor dos-col arriba" style="margin-top:0">
  <div>
    {heading("experiencia. excelencia", "Misión", "amarillo")}
    <p>Contribuir activamente en la formación integral de la persona, buscando la excelencia académica en el alumno, formando personas que impacten positivamente en su entorno; comprometidos con ellos, con su familia y con su patria. Desarrollo de habilidades académicas para la vida cotidiana e independiente, fortaleciendo habilidades emocionales que logren conductas adaptativas generando así que el alumno sea reconocido con valía y estima en una sociedad.</p>
    <img src="/assets/img/alumnos-cancha.jpg" alt="Alumnos de Luminis en la cancha" loading="lazy">
  </div>
  <div>
    {heading("nuestro", "Reto", "amarillo")}
    <p>Conocer el potencial de todo alumno  y adecuarnos a sus necesidades, insertándolos en un ambiente regular, feliz e inclusivo en el que se reconozcan y respeten las distintas debilidades, virtudes y fortalezas únicas de cada alumno, que les brindarán la capacidad de brillar con luz propia, de ser personas felices, comprometidas con un cambio.</p>
  </div>
</div></section>

<section class="fondo-gris" style="padding-bottom:110px"><div class="contenedor">
  <div class="contadores">
    <div class="contador"><div class="cifra"><span class="contar" data-fin="25">0</span>+</div><small>años</small></div>
    <div class="contador"><div class="cifra"><span class="contar" data-fin="7000">0</span></div><small>alumnos</small></div>
    <div class="contador"><div class="cifra"><span class="contar" data-fin="200">0</span>+</div><small>profesores</small></div>
    <div class="contador"><div class="cifra"><span class="contar" data-fin="2000">0</span>+</div><small>familias</small></div>
  </div>
  <div style="margin-top:80px" class="aparece">
    {heading("luminis se funda", "1996")}
    <p>Se fundamenta en el concepto de la personalidad armónica del individuo, privilegiando el pensamiento crítico, cultivando la imaginación, la creatividad y la sensibilidad estética: despertando las capacidades para discernir y elegir.</p>
    <p style="margin-top:20px">LUMINIS rescata los objetivos auténticos del quehacer educativo, apostando por una educación humanista, que tenga como fin último el ser humano ofreciendo una educación nutrida de valores, con un alto respeto de dignidad de la persona y con un profundo sentir de libertad, justicia y tolerancia.</p>
    <div class="barra"><div class="etq"><span>Seres íntegros</span><span>80%</span></div><div class="pista"><div class="relleno" data-pct="80"></div></div></div>
    <div class="barra"><div class="etq"><span>Crear valor</span><span>90%</span></div><div class="pista"><div class="relleno" data-pct="90"></div></div></div>
    <div class="barra"><div class="etq"><span>Crear felicidad</span><span>85%</span></div><div class="pista"><div class="relleno" data-pct="85"></div></div></div>
  </div>
</div></section>
{HABILIDADES}"""

PLAN = f"""{cabecera("Plan de Estudio", [("Planes de estudio", None)])}
<section class="seccion"><div class="contenedor centro">
  {heading("El éxito inicia aquí", "Porqué elegir Prepa Luminis")}
  <p style="max-width:900px;margin:0 auto">Nuestro Plan Educativo es de tres años escolarizados, divididos en seis semestres, donde al término del bachillerato también concluirás la carrera Técnica en Informática Administrativa que, junto a la certificación en el idioma inglés y la formación humana que desarrollarás, te permitirá afrontar los retos de un mundo tan disruptivo y cambiante. Te damos las herramientas para construir tu camino y alcanzar tus sueños logrando un aprendizaje para toda la vida.</p>
</div></section>
{plan_estudios()}
{HABILIDADES}
{inversion("1,200", centrado=False)}
{CTA}"""

FOTOS = [("Cancha.jpg", "Cancha deportiva"), ("Salones1.jpg", "Salones"), ("photo1652726389-14.jpg", "Instalaciones"),
         ("photo1652726389-9.jpg", "Instalaciones"), ("photo1652726389-10.jpg", "Alumnos"), ("photo1652726389-11.jpg", "Instalaciones"),
         ("photo1652727082.jpg", "Instalaciones"), ("photo1652726389-15.jpg", "Instalaciones"), ("photo1652726389.jpg", "Instalaciones"),
         ("photo1652726389-8.jpg", "Instalaciones"), ("photo-2022-05-16.jpg", "Instalaciones"), ("alumnos-selfie.jpg", "Alumnos"), ("alumnos-platicando.jpg", "Alumnos"), ("alumnas-estudiando.jpg", "Alumnas estudiando"), ("alumnos-cancha.jpg", "Alumnos en la cancha")]
GAL = "".join(f'<a href="/assets/img/{f}" class="foto-gal"><img src="/assets/img/{f}" alt="{a} de Prepa Luminis" loading="lazy"></a>' for f, a in FOTOS)

GALERIA = f"""{cabecera("Galería Luminis", [("Galería", None)])}
<section class="seccion"><div class="contenedor centro">
  {heading("Prepa Luminis", "Nuevas Instalaciones!")}
  <p>Ven a conocer a donde se construye el éxito<br>Acompañándote en tu futuro profesional</p>
  <div class="galeria">{GAL}</div>
</div></section>
{CTA}"""

CONTACTO = f"""{cabecera("Contacto", [("Contacto", None)])}
<section class="seccion"><div class="contenedor contacto">
  <div class="aparece">
    {heading("No esperes mas", "Contáctanos")}
    <p style="margin-bottom:40px">En nuestras NUEVAS instalaciones te esperamos para iniciar tu FUTURO PROFESIONAL</p>
    <div class="dato"><i class="flaticon-world-globe"></i><div><h5>Dirección</h5><p>Av. Ignacio Comonfort 400,  50160 Toluca</p></div></div>
    <div class="dato"><i class="flaticon-envelope"></i><div><h5>Correo</h5><p><a href="mailto:informes@luminis.edu.mx">informes@luminis.edu.mx</a></p></div></div>
    <div class="dato"><i class="flaticon-phone-1"></i><div><h5>Teléfono:</h5><p><a href="tel:+527222111893">722 2111893</a><br><a href="tel:+527222084700">722 2084700</a><br><a href="tel:+527223193900">722 3193900</a></p></div></div>
  </div>
  <form class="form-caja aparece" id="form-contacto" novalidate>
    <h2>¿List@ para iniciar?</h2>
    <p class="nota">Requerimos que llenes los datos marcados con *</p>
    <input type="text" name="nombre" placeholder="Tu Nombre *" required autocomplete="name">
    <input type="email" name="correo" placeholder="Tu Correo *" required autocomplete="email">
    <input type="tel" name="telefono" placeholder="Tu Teléfono *" required autocomplete="tel">
    <textarea name="mensaje" placeholder="Mensaje..."></textarea>
    <button type="submit" class="boton">Enviar mensaje <i class="fab fa-whatsapp"></i></button>
  </form>
</div></section>
<section class="seccion" style="padding-top:0"><div class="contenedor">
  <div class="centro">{heading("Nos encuentras aquí", "Visítanos")}</div>
  <div class="mapa"><iframe src="{MAPA}" title="Mapa de Prepa Luminis" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
"""

ERROR404 = f"""{cabecera("Página no encontrada", [("404", None)])}
<section class="seccion"><div class="contenedor centro">
  {heading("Error 404", "Esta página no existe")}
  <p style="margin-bottom:30px">Es posible que la dirección haya cambiado. Te invitamos a volver al inicio.</p>
  <a class="boton" href="/">Ir al inicio</a>
</div></section>
"""

PAGINAS = [
    ("index.html", "/", "inicio", "Prepa Luminis | Preparatoria en Toluca — Aprendizaje para toda la vida",
     "Preparatoria Luminis en Toluca: bachillerato de seis semestres con carrera técnica en Informática Administrativa, inglés y formación socioemocional.", INICIO),
    ("prepa-luminis/index.html", "/prepa-luminis/", "prepa", "Nosotros | Prepa Luminis Toluca",
     "Conoce Preparatoria Luminis: comunicación y liderazgo, administración y negocios, toma de decisiones y formación socioafectiva.", NOSOTROS),
    ("fundacion/index.html", "/fundacion/", "prepa", "Acerca de Luminis: fundadora, misión y reto | Prepa Luminis",
     "Luminis se funda en 1996 por Miss Mary Morales. Conoce nuestra misión, nuestro reto y más de 25 años de educación humanista.", FUNDACION),
    ("plan-de-estudios/index.html", "/plan-de-estudios/", "plan", "Plan de estudios e inversión | Prepa Luminis Toluca",
     "Plan de estudios de seis semestres de Prepa Luminis, materias por semestre, paraescolares y costos de inscripción y colegiatura.", PLAN),
    ("galeria/index.html", "/galeria/", "galeria", "Galería: nuevas instalaciones | Prepa Luminis",
     "Conoce las nuevas instalaciones de Preparatoria Luminis en Toluca: salones, cancha y espacios para tu futuro profesional.", GALERIA),
    ("contacto/index.html", "/contacto/", "contacto", "Contacto | Prepa Luminis Toluca",
     "Contáctanos: Av. Ignacio Comonfort 400, Sta Ana Tlapaltitlán, Toluca. Teléfonos 722 211 1893, 722 208 4700 y 722 319 3900.", CONTACTO),
    ("404.html", "/404.html", "", "Página no encontrada | Prepa Luminis", "La página que buscas no existe.", ERROR404),
]

for archivo, ruta, activo, titulo, desc, cuerpo in PAGINAS:
    p = os.path.join(OUT, archivo)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    html = head(titulo, desc, ruta) + header(activo) + cuerpo + FOOTER
    if archivo == "404.html":
        html = html.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"')
    open(p, "w", encoding="utf-8").write(html)

# sitemap, robots y llms.txt
import datetime
HOY = datetime.date.today().isoformat()
urls = [r for _, r, *_ in PAGINAS if r != "/404.html"]
GAL_IMGS = [f for f, _ in FOTOS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for u in urls:
    imgs = GAL_IMGS if u == "/galeria/" else [OG_IMG.get(u, "banner-1.jpg")]
    im = "".join(f"<image:image><image:loc>{DOMINIO}/assets/img/{i}</image:loc></image:image>" for i in imgs)
    sm += f"  <url><loc>{DOMINIO}{u}</loc><lastmod>{HOY}</lastmod>{im}</url>\n"
sm += "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)

BOTS = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
        "Claude-User", "anthropic-ai", "PerplexityBot", "Perplexity-User", "Applebot", "Applebot-Extended", "meta-externalagent",
        "Amazonbot", "DuckAssistBot", "CCBot"]
rb = "# Prepa Luminis: el sitio puede ser leído por buscadores y asistentes de IA\n\n"
rb += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in BOTS)
rb += f"User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {DOMINIO}/sitemap.xml\n"
open(os.path.join(OUT, "robots.txt"), "w").write(rb)

LLMS = f"""# Preparatoria Luminis (Prepa Luminis)

> Preparatoria privada en Toluca de Lerdo, Estado de México. Plan educativo de tres años escolarizados divididos en seis semestres; al término del bachillerato también se concluye la carrera Técnica en Informática Administrativa, junto con la certificación en el idioma inglés y formación humana. Forma parte del Centro Educativo Luminis, fundado en 1996.

## Datos clave
- Nombre: Preparatoria Luminis ("Prepa Luminis"). Lema: Ideas brillantes en educación.
- Dirección: {DIRECCION}
- Teléfonos: 722 211 1893, 722 208 4700, 722 319 3900
- WhatsApp de informes: +52 729 105 2818
- Correo: informes@luminis.edu.mx
- Ejes de formación: administración y negocios; comunicación y liderazgo; toma de decisiones y formación socioafectiva.
- Sistema de mentorías para acompañar a cada estudiante.
- Paraescolares en todos los semestres: habilidades socioemocionales, apreciación y expresión artística, estrategias para el aprendizaje, taller deportivo y taller artístico.
- Fundadora: Miss Mary Morales, maestra normalista. Luminis se funda en 1996.
- Centro Educativo Luminis: 4 planteles en el valle de Toluca y Metepec; también ofrece educación básica (https://luminis.edu.mx/).

## Inversión (según el sitio)
- Examen de admisión: $1,300 pago único (en la página Plan de estudios aparece como $1,200). Incluye valoración psicopedagógica ($1,200) y seguro escolar semestral ($500).
- Inscripción: $7,000. Reinscripción: $6,100.
- Colegiatura: $4,100, 6 mensualidades por semestre.

## Páginas
- [Inicio]({DOMINIO}/): presentación, plan de estudios resumido, inversión y ubicación.
- [Nosotros]({DOMINIO}/prepa-luminis/): ejes de formación y modelo educativo.
- [Fundación]({DOMINIO}/fundacion/): historia, fundadora, misión y reto.
- [Plan de estudios]({DOMINIO}/plan-de-estudios/): materias de los seis semestres e inversión.
- [Galería]({DOMINIO}/galeria/): fotos de las instalaciones y alumnos.
- [Contacto]({DOMINIO}/contacto/): datos de contacto, formulario por WhatsApp y mapa.

## Plan de estudios por semestre
""" + "\n".join(f"- Semestre {i}: " + ", ".join(m) + "." for i, m in enumerate(SEMESTRES, 1)) + """

## Otros perfiles
- Facebook: https://www.facebook.com/Luminis.edu
- Instagram: https://www.instagram.com/c.e.luminis/
- X: https://x.com/LuminisEdu
- Skolar.mx: https://www.skolar.mx/escuela/prepa-luminis-toluca
"""
open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(LLMS)
print("ok")
