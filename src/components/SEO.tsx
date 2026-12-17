import { useEffect } from 'react'

type SEOProps={title:string;description:string;path:string;type?:'website'|'article';image?:string}
export function SEO({title,description,path,type='website',image='/og-image.svg'}:SEOProps){
 useEffect(()=>{
  document.title=title
  const set=(name:string,content:string,property=false)=>{let e=document.querySelector<HTMLMetaElement>(`meta[${property?'property':'name'}="${name}"]`);if(!e){e=document.createElement('meta');e.setAttribute(property?'property':'name',name);document.head.append(e)}e.content=content}
  const canonicalUrl=`${window.location.origin}${path}`
  const socialImage=image.startsWith('http')?image:`${window.location.origin}${image}`
  set('description',description);set('og:title',title,true);set('og:description',description,true);set('og:type',type,true);set('og:image',socialImage,true);set('og:url',canonicalUrl,true);set('twitter:card','summary_large_image');set('twitter:title',title);set('twitter:description',description);set('twitter:image',socialImage)
  const canonical=document.querySelector<HTMLLinkElement>('link[rel="canonical"]')??document.createElement('link');canonical.rel='canonical';canonical.href=canonicalUrl;document.head.append(canonical)
 },[title,description,path,type,image])
 return null
}
