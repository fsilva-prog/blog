// Recepción del estudio (oficina de Felipe): adónde va el formulario de contacto y con qué consentimiento.
// El texto y su versión son COPIA EXACTA de packages/oficina-core/src/estudio/consentimiento.ts (repositorio
// simplificalo-platform): la recepción guarda la versión y el hash de SU texto; si aquí se muestra otro, no calza.
// Cambiar el texto = nueva versión en los dos lados, con aprobación de Felipe.

export const RECEPCION_CONTACTO_URL = 'https://consulta.felipesilvalanderos.cl/recepcion/contacto';

// Site key PÚBLICA del widget Cloudflare Turnstile de felipesilvalanderos.cl (no es un secreto). Mientras Felipe no cree
// el widget, va la clave de prueba de Cloudflare que siempre aprueba: NO publicar con ella.
export const TURNSTILE_SITEKEY = '1x00000000000000000000AA';

export const CONSENTIMIENTO_VERSION = 'contacto-blog-v1';
export const CONSENTIMIENTO_TEXTO =
  'Autorizo a Felipe Silva Landeros, abogado, a tratar los datos que entrego en este formulario (nombre, correo, ' +
  'teléfono y mensaje) solo para responder mi consulta y, si lo pido, agendar una asesoría. Mis datos no se ' +
  'comparten con terceros y se tratan bajo secreto profesional, conforme a la Ley 21.719. Puedo pedir acceso, ' +
  'rectificación o supresión escribiendo a fsilva@simplificalo.cl.';
