// Recepción del estudio (oficina de Felipe): adónde va el formulario de contacto y con qué consentimiento.
// El texto y su versión son COPIA EXACTA de packages/oficina-core/src/estudio/consentimiento.ts (repositorio
// simplificalo-platform): la recepción guarda la versión y el hash de SU texto; si aquí se muestra otro, no calza.
// Cambiar el texto = nueva versión en los dos lados, con aprobación de Felipe.

export const RECEPCION_CONTACTO_URL = 'https://consulta.felipesilvalanderos.cl/recepcion/contacto';

// Site key PÚBLICA del widget Cloudflare Turnstile de felipesilvalanderos.cl (no es un secreto: va en el HTML). La creó
// Felipe el 01-12 (Llavero: simplificalo-oficina-recepcion / TURNSTILE_SITE_KEY). Su secreto vive solo en el servidor.
export const TURNSTILE_SITEKEY = '0x4AAAAAAGb4mVVDob4-SPGc';

export const CONSENTIMIENTO_VERSION = 'contacto-blog-v1';
// Aprobado por Felipe el 01-12-2026. «Política de privacidad» se enlaza a /privacidad en el formulario.
export const CONSENTIMIENTO_TEXTO =
  'Autorizo a Sociedad de Profesionales Simplificalo Ltda., a través del abogado Felipe Silva Landeros, a tratar los ' +
  'datos que entrego en este formulario (nombre, correo, teléfono y mensaje) para responder mi consulta y, si lo pido, ' +
  'agendar una asesoría. Los datos se tratan bajo secreto profesional y no se venden ni se ceden. Para operar se apoyan ' +
  'en proveedores tecnológicos que actúan por encargo, algunos ubicados fuera de Chile, entre ellos servicios de ' +
  'alojamiento, de seguridad y de inteligencia artificial que ayudan a ordenar y responder las consultas. Se conservan ' +
  'mientras dure la atención y hasta 12 meses después de mi último contacto. Puedo pedir acceso, rectificación, ' +
  'supresión u oposición escribiendo a fsilva@simplificalo.cl, conforme a la Ley 21.719. Declaro ser mayor de 18 años. ' +
  'Más información en la Política de privacidad.';

/** Ayuda bajo el campo del mensaje (aprobada por Felipe). */
export const AYUDA_MENSAJE =
  'Cuéntame tu caso en pocas líneas. No incluyas datos de salud ni información de otras personas que no sea necesaria';
