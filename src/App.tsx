import { BrowserRouter, Route, Routes } from 'react-router-dom'
import { SiteLayout } from './components/SiteLayout'
import { HomePage } from './pages/HomePage'
import { CategoryPage, AboutPage, ContactPage, LegalPage, ThankYouPage } from './pages/Pages'
import { BlogIndex, ArticlePage } from './pages/Blog'
import { articles } from './data/articles'

export default function App() {
  return <BrowserRouter><Routes><Route element={<SiteLayout />}>
    <Route index element={<HomePage />} />
    <Route path="tartas-personalizadas" element={<CategoryPage kind="custom" />} />
    <Route path="tartas-especiales/cheesecake" element={<CategoryPage kind="cheesecake" />} />
    <Route path="postres" element={<CategoryPage kind="desserts" />} />
    <Route path="eventos-y-mesas-dulces" element={<CategoryPage kind="events" />} />
    <Route path="sobre-dulce-atelier" element={<AboutPage />} />
    <Route path="contacto" element={<ContactPage />} />
    <Route path="gracias" element={<ThankYouPage />} />
    <Route path="blog" element={<BlogIndex />} />
    {articles.map(article => <Route key={article.slug} path={`blog/${article.slug}`} element={<ArticlePage article={article} />} />)}
    {['aviso-legal', 'privacidad', 'cookies', 'condiciones'].map(path => <Route key={path} path={path} element={<LegalPage kind={path} />} />)}
    <Route path="*" element={<LegalPage kind="not-found" />} />
  </Route></Routes></BrowserRouter>
}
