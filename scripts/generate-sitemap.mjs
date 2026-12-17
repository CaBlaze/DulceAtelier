import { writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'

const siteUrl = process.env.SITE_URL?.replace(/\/$/, '')
if (!siteUrl) {
  console.warn('SITE_URL is unset: skipping domain-specific sitemap generation. Set SITE_URL before publication.')
  process.exit(0)
}
const routes = ['/', '/tartas-personalizadas', '/tartas-especiales/cheesecake', '/postres', '/eventos-y-mesas-dulces', '/sobre-dulce-atelier', '/contacto', '/blog', '/blog/elegir-tarta-celebracion', '/blog/tartas-elegantes-cumpleanos', '/blog/sabores-para-tartas', '/aviso-legal', '/privacidad', '/cookies', '/condiciones']
const urls = routes.map(path => `  <url><loc>${siteUrl}${path}</loc></url>`).join('\n')
const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`
await writeFile(resolve('dist/sitemap.xml'), xml, 'utf8')
await writeFile(resolve('dist/robots.txt'), `User-agent: *\nAllow: /\nSitemap: ${siteUrl}/sitemap.xml\n`, 'utf8')
console.log(`Generated sitemap for ${siteUrl}`)
