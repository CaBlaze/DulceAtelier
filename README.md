# Dulce Atelier · Ecosistema web

Web editorial y comercial desarrollada con React, TypeScript y Vite para la propuesta de repostería artesanal Dulce Atelier y su blog, El Rincón Dulce. El proyecto se mantiene como consulta y solicitud de información; no incluye checkout ni pagos.

> **Estado:** proyecto de marca en validación. No publicar como negocio operativo sin completar los datos comerciales, de producción, privacidad y legales incluidos en [`docs/pendientes.md`](docs/pendientes.md).

## Requisitos e instalación

- Node.js 22 LTS (o compatible con las versiones del lockfile).
- npm.

```bash
npm install
npm run dev
```

Vite muestra la dirección local en terminal. La app funciona en modo local sin servicios externos, salvo las fuentes Google Fonts y fotografías temporales de Unsplash.

## Verificaciones y build

```bash
npm run lint
npm run build
npm run preview
```

TypeScript y Vite compilan a `dist/`. El build genera sitemap y robots específicos si se define `SITE_URL`; sin dominio confirmado, el script lo advierte y no inventa un dominio.

## Variables de entorno

Copia `.env.example` como `.env.local` si vas a configurar una integración real. Consulta [`docs/configuracion.md`](docs/configuracion.md). `VITE_FORM_ENDPOINT` conecta las consultas y `VITE_LEAD_ENDPOINT` conecta, de forma independiente, la solicitud de guía y el consentimiento opcional de novedades. No introducir claves privadas en variables `VITE_*`; se incorporan al JavaScript público. Sin endpoint, el formulario explica que no envía datos. La página de agradecimiento aparece solo tras confirmación del endpoint de consultas.

## Estructura

- `src/pages/`: inicio, servicios, contacto, legales y blog.
- `src/components/`: layout, navegación y SEO.
- `src/data/articles.ts`: artículos y metadatos editoriales.
- `public/downloads/`: guía PDF descargable.
- `docs/`: arquitectura, SEO, contenido, configuración, checklist y pendientes.

## GitHub y Vercel (posteriormente)

1. Confirmar acceso a Git y GitHub CLI (`gh auth status`) y revisar que no haya secretos ni datos personales.
2. Crear un repositorio privado `dulce-atelier-web` o conectar uno existente; revisar la rama `main` y los cambios antes de hacer push.
3. En Vercel, importar el repositorio: preset Vite, comando `npm run build`, salida `dist` e instalación `npm install`.
4. Configurar `SITE_URL` con el dominio real para generar sitemap. Añadir `VITE_FORM_ENDPOINT` únicamente después de validar el proveedor, la privacidad y el endpoint.
5. Verificar rutas directas, recarga, formulario, consentimiento, SEO y datos legales en preview antes de autorizar una publicación.

No se ha desplegado a producción. La configuración de reescrituras de React Router se encuentra en `vercel.json`.

## Decisiones y pendientes

La arquitectura SEO y los artículos siguen el Entregable 4. Las estimaciones de keywords son hipótesis, no mediciones. Las fotografías son referencias de stock y no trabajos reales de Dulce Atelier. Datos de titular, precios, ingredientes, alérgenos, catálogo, logística, correo, dominio y políticas deben ser validados. Ver [`docs/checklist_lanzamiento.md`](docs/checklist_lanzamiento.md) y [`docs/pendientes.md`](docs/pendientes.md).
