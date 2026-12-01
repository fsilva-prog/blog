from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
d=Document()
for s in d.sections: s.left_margin=s.right_margin=Cm(2.5); s.top_margin=s.bottom_margin=Cm(2.5)
st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(12)
def P(t,bold=False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,space=8):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=bold; p.alignment=align; p.paragraph_format.space_after=Pt(space); return p
P("SOLICITA REGULARIZACIÓN DE DEUDAS MUNICIPALES CON CONDONACIÓN DE INTERESES Y MULTAS — ARTÍCULO DÉCIMO TRANSITORIO DE LA LEY N° 21.850",True,WD_ALIGN_PARAGRAPH.LEFT,14)
P("Señor(a) Alcalde(sa) de la Ilustre Municipalidad de [comuna]:",True)
P("[Nombre completo], cédula de identidad N° [RUT], domiciliado(a) en [dirección completa, comuna], correo electrónico [correo], teléfono [número], [solo si actúa por otro: en representación de [nombre o razón social], RUT [RUT], según consta en [poder o escritura de personería] que acompaño], respetuosamente digo:")
P("Que, conforme al artículo décimo transitorio de la Ley N° 21.850, publicada en el Diario Oficial el 17 de octubre de 2026, y dentro del plazo de doce meses que esa norma establece, vengo en solicitar la regularización de las siguientes deudas por derechos municipales, devengadas entre el 1 de enero de 2023 y el 31 de diciembre de 2025 y actualmente impagas, con condonación total de sus intereses y multas:")
for t in ["1. Patente [comercial / profesional / industrial / de alcoholes / otra], rol N° [número], períodos [semestres y años].","2. Permiso de circulación del vehículo placa patente [PPU], años [años].","3. Derechos de aseo del inmueble rol de avalúo N° [número], ubicado en [dirección], períodos [años].","[Borre los números que no correspondan.]"]: P(t,space=4)
P("[Opcional, solo si hay juicio de cobro: Las deudas indicadas en el número [ ] se encuentran en cobranza judicial en la causa rol [ ], seguida ante [tribunal], en la que no se ha dictado sentencia definitiva.]")
P("[Opcional, solo si necesita cuotas: Solicito además que se autorice el pago en cuotas dentro del plazo legal, porque [explique brevemente la razón, por ejemplo: mis ingresos mensuales no me permiten pagar el total de una sola vez].]")
P("Acompaño: [copia de la cédula de identidad; certificado o detalle de deuda, si lo tiene; poder o escritura de personería, si actúa por otro; y los demás antecedentes que exija esta municipalidad].")
P("POR TANTO, solicito a usted:",True)
for t in ["1. Acoger esta solicitud y resolverla dentro del plazo de treinta días hábiles contado desde su presentación, según lo dispone la ley.","2. Condonar la totalidad de los intereses y multas de las deudas individualizadas.","3. Emitir en la misma resolución el giro por el capital adeudado más los reajustes legales, y otorgar el plazo legal de doce meses desde la resolución para pagarlo, o de treinta y seis meses en el caso de los derechos de aseo.","4. Renunciar expresamente al ejercicio de la acción de cobro respecto de los períodos que sean susceptibles de ser declarados prescritos.","5. [Solo si hay juicio:] Una vez acreditado el pago, desistirse de la acción de cobro judicial en la causa indicada.","6. Notificarme de todas las actuaciones y de la resolución al correo electrónico [correo]."]: P(t,space=4)
P("")
P("[Lugar y fecha]",align=WD_ALIGN_PARAGRAPH.LEFT,space=36)
P("____________________________",align=WD_ALIGN_PARAGRAPH.LEFT,space=2)
P("[Nombre y RUT de quien firma]",align=WD_ALIGN_PARAGRAPH.LEFT)
d.add_page_break()
P("Cómo usar este modelo",True,WD_ALIGN_PARAGRAPH.LEFT)
for t in ["Antes de presentarla, revise en la página web de su municipalidad, o pregunte en Rentas o en Tesorería municipal, qué antecedentes exige para este beneficio, y adjúntelos.","Incluya solo deudas de los años 2023, 2024 y 2025. No incluya deudas más antiguas: podrían estar prescritas y, si las menciona, podría interrumpir esa prescripción. Esas se piden aparte.","Presente una solicitud por cada municipalidad a la que le deba.","Entréguela en la Oficina de Partes de la municipalidad, o por la vía digital que esta habilite, entre el 1 de diciembre de 2026 y, por precaución, el 30 de noviembre de 2027.","Lleve dos copias y pida que le timbren una con la fecha de recepción. Desde esa fecha corren los 30 días hábiles que tiene la municipalidad para responder.","Después de la resolución, pague dentro del plazo. Si no paga a tiempo, pierde el beneficio y vuelven a cobrarle todos los intereses y multas.","Este modelo es una guía general. Si su caso es complejo, por ejemplo si hay un juicio de cobro o deudas muy antiguas, conviene revisarlo con un abogado."]: P("• "+t,space=6)
P("Modelo preparado por Felipe Silva Landeros, abogado. felipesilvalanderos.cl",align=WD_ALIGN_PARAGRAPH.LEFT)
d.save('/home/claude/blog/public/descargas/modelo-solicitud-condonacion-municipal.docx')
