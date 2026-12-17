# Arquitectura

Aplicación cliente creada con React, TypeScript y Vite. `src/App.tsx` define el mapa de rutas con React Router; `src/components` reúne navegación, layout y SEO; `src/pages` contiene vistas por página, y `src/data/articles.ts` mantiene el contenido editorial separado de la presentación.

Las páginas comparten tipografía, tokens de color y componentes visuales, pero las páginas de producto/servicio presentan recorridos y composiciones diferentes. No hay checkout, pagos ni persistencia local de consultas. La lógica del formulario acepta un endpoint externo mediante `VITE_FORM_ENDPOINT` y solo muestra confirmación tras una respuesta HTTP satisfactoria.

La app implementa metadatos en cliente. Para indexación óptima a escala se recomienda evaluar renderizado estático/prerender de rutas; las rutas de React Router se reescriben a `index.html` en Vercel.
