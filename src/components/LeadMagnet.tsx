import { useState } from 'react'
import type { FormEvent } from 'react'
import { Download } from 'lucide-react'

export function LeadMagnet(){
 const endpoint=import.meta.env.VITE_LEAD_ENDPOINT as string|undefined
 const [message,setMessage]=useState('')
 async function submit(event:FormEvent<HTMLFormElement>){
  event.preventDefault()
  if(!endpoint){setMessage('La suscripción por correo todavía no está conectada. No hemos enviado ni almacenado tu dirección. Puedes descargar la guía directamente abajo.');return}
  const form=event.currentTarget;const data=new FormData(form)
  setMessage('Enviando…')
  try{const response=await fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:data.get('email'),guideRequested:true,newsletterConsent:data.get('newsletter')==='on'})});if(!response.ok)throw new Error('Provider error');setMessage('Solicitud confirmada por el servicio configurado. Descarga la guía desde el enlace.');form.reset()}catch{setMessage('No se pudo confirmar la solicitud. No consideres tu dirección suscrita; prueba la descarga directa.')}
 }
 return <div className="lead-magnet"><form onSubmit={submit}><div className="field"><label htmlFor="guide-email">Recibe la guía por correo (integración pendiente)</label><input id="guide-email" name="email" type="email" autoComplete="email" placeholder="tu@email.com" required/></div><label className="check"><input type="checkbox" name="guideConsent" required/>Solicito el envío de esta guía por correo y he leído la <a href="/privacidad">política de privacidad</a>.</label><label className="check"><input type="checkbox" name="newsletter"/>Quiero recibir novedades editoriales por correo (opcional).</label><button className="button" type="submit">Solicitar la guía <Download size={14}/></button>{message&&<p className="form-alert" role="status">{message}</p>}</form><a className="text-link" href="/downloads/guia-elegir-tarta.pdf" download>O descargar directamente, sin dejar tu correo <Download size={13}/></a></div>
}
