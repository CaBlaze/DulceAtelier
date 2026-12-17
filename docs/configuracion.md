# Configuración, ejecución y Vercel

## Local

1. Instalar Node.js 22 LTS o compatible.
2. Ejecutar `npm install`.
3. Copiar `.env.example` a `.env.local` si se va a configurar un endpoint real. No subir archivos `.env*` con valores privados.
4. `npm run dev` inicia Vite; `npm run lint` ejecuta Oxlint; `npm run build` ejecuta TypeScript, compila en `dist` y genera sitemap si `SITE_URL` está definido.

## Formulario

`VITE_FORM_ENDPOINT` debe apuntar a un endpoint HTTPS propio o de un proveedor que acepte JSON vía POST con campos `name`, `email`, `phone`, `celebration`, `date`, `guests`, `product`, `budget` y `message`. El endpoint debe implementar validación de servidor, protección antispam, limitación de solicitudes, privacidad, almacenamiento autorizado y CORS apropiado. Nunca incorporar secretos en variables `VITE_*` porque se publican en el bundle. Sin endpoint, el formulario informa claramente que no envía datos. La página de gracias solo se muestra tras respuesta HTTP correcta.

El formulario de la guía usa `VITE_LEAD_ENDPOINT`, separado del formulario de consultas. Envía email, solicitud de guía y consentimiento opcional a novedades. Sin endpoint no envía ni almacena datos; la descarga directa sigue disponible.

## Vercel (sin desplegar)

Importar el repositorio GitHub en Vercel; Framework Preset: Vite; Build Command: `npm run build`; Output Directory: `dist`; Install Command: `npm install`. Añadir `SITE_URL` con el dominio real para generar sitemap/robots del sitio. Añadir `VITE_FORM_ENDPOINT` solo cuando exista integración verificada. `vercel.json` reescribe las rutas a `index.html` para React Router. No se ha realizado ningún despliegue.
