# SEO técnico y de contenidos

La arquitectura sigue el Entregable 4: hogar, tartas personalizadas, cheesecake, postres, eventos, marca, blog, tres URLs editoriales pedidas y contacto/legal. Las palabras clave objetivo de los artículos son las del documento: “cómo elegir una tarta para una celebración”, “tartas elegantes para cumpleaños” y “sabores para tartas de cumpleaños”.

El Excel define 42 keywords, seis clústeres y calendario editorial. Sus volúmenes y dificultades son estimaciones de planificación; validar con Keyword Planner, Trends y Search Console. No se han copiado términos locales que dependan de dirección, reparto o recogida no confirmados.

Metadatos únicos se actualizan en cada ruta. Cada artículo publica JSON-LD BlogPosting, navegación breadcrumbs y enlaces internos. No se marca Product ni LocalBusiness: faltan datos reales. Las URLs canónicas toman el origen activo. Configurar `SITE_URL` para generar sitemap.xml y robots.txt de producción durante el build. Los artículos son contenido cliente-renderizado; evaluar prerender/SSR antes de una estrategia de indexación exigente.
