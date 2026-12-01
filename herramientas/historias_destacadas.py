from playwright.sync_api import sync_playwright
from render import FONTS
S=[
("ley-1","LEY 21.850","Los plazos que no debes dejar pasar","Casi todos los beneficios de la nueva ley tienen fecha de vencimiento. Aquí van los cinco más importantes."),
("ley-2","MAYORES DE 65 · CONTRIBUCIONES","Hasta el 31 de diciembre de 2026","Presenta la declaración jurada en sii.cl para quedar exento de contribuciones de tu vivienda desde 2027. El trámite es gratis."),
("ley-3","MUNICIPIO · PATENTES, PERMISOS Y ASEO","Hasta el 30 de noviembre de 2027","Pide por escrito la condonación total de intereses y multas de las deudas de 2023 a 2025. Si dejas de pagar las cuotas, la deuda revive."),
("ley-4","DONACIONES A TUS HIJOS","Hasta noviembre de 2027","Desde el 1 de diciembre de 2026 puedes donar pagando la mitad del impuesto. Una sola vez por donante, y sin insinuación judicial."),
("ley-5","TESORERÍA","Hasta el 15 de abril de 2027","Mipymes y personas naturales pueden regularizar deudas vencidas hasta el 31 de diciembre de 2025, con condonación de intereses y multas."),
("ley-6","IMPUESTO SUSTITUTIVO DE 10%","Hasta el 17 de junio de 2027","Permite pagar un 10% sobre las utilidades acumuladas en la empresa. Conviene hacer la cuenta completa antes de declarar."),
("yo-1","SOBRE MÍ","Hola, soy Felipe","Abogado tributario y societario en Puerto Montt, docente de Derecho Societario y fundador de Simplificalo, una plataforma contable que programé yo mismo."),
("yo-2","QUÉ ENCUENTRAS AQUÍ","Leyes e impuestos, en simple","Lo que afecta a tu bolsillo y a tu pyme, explicado sin letra chica. Y guías gratis en mi blog."),
]
tpl=lambda k,h,p,dark:f"""<html><head><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{'#14182b' if dark else '#f4ece0'};color:{'#f4ece0' if dark else '#1c1b19'};position:relative}}
.k{{position:absolute;left:90px;right:90px;top:420px;font-family:Sans;font-weight:500;font-size:36px;letter-spacing:4px;color:#a8812f}}
.r{{position:absolute;left:90px;top:500px;width:120px;height:4px;background:#a8812f}}
h1{{position:absolute;left:90px;right:90px;top:580px;font-family:Display;font-weight:400;font-size:112px;line-height:1.04}}
p{{position:absolute;left:90px;right:90px;top:1080px;font-family:Serif;font-style:italic;font-size:52px;line-height:1.38;color:{'#cfc6b6' if dark else '#5d5a53'}}}
.f{{position:absolute;left:90px;bottom:260px;font-family:Sans;font-weight:500;font-size:32px;letter-spacing:3px;color:#a8812f}}
</style></head><body><div class="k">{k}</div><div class="r"></div><h1>{h}</h1><p>{p}</p>
<div class="f">FELIPESILVALANDEROS.CL · ENLACE EN MI PERFIL</div></body></html>"""
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    for n,k,h,p in S:
        open('/tmp/h.html','w').write(tpl(k,h,p,n.startswith('yo')))
        pg.goto("file:///tmp/h.html"); pg.wait_for_timeout(250)
        pg.screenshot(path=f"/home/claude/work/out/destacada-{n}.png")
    b.close()
