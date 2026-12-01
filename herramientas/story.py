import base64
from playwright.sync_api import sync_playwright
from render import FONTS
img=base64.b64encode(open('/home/claude/blog/public/img/derecho/iusif-reajuste.png','rb').read()).decode()
html=f"""<html><head><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#f4ece0;color:#1c1b19;position:relative}}
.k{{position:absolute;left:90px;top:230px;font-family:Sans;font-weight:500;font-size:34px;letter-spacing:4px;color:#a8812f}}
.im{{position:absolute;left:90px;top:320px;width:900px;box-shadow:0 10px 30px rgba(0,0,0,.12)}}
.chip{{position:absolute;left:90px;top:900px;background:#1c1b19;color:#f4ece0;font-family:Sans;font-weight:500;font-size:32px;letter-spacing:3px;padding:14px 22px 12px;border-radius:4px}}
h1{{position:absolute;left:90px;right:90px;top:1000px;font-family:Display;font-weight:400;font-size:118px;line-height:1.05}}
p{{position:absolute;left:90px;right:90px;top:1300px;font-family:Serif;font-style:italic;font-size:46px;line-height:1.35;color:#5d5a53}}
.f{{position:absolute;left:90px;bottom:230px;font-family:Sans;font-weight:500;font-size:32px;letter-spacing:3px;color:#a8812f}}
</style></head><body>
<div class="k">NORMA Y PROCESO</div><img class="im" src="data:image/png;base64,{img}">
<div class="chip">NUEVO ARTÍCULO EN MI BLOG</div>
<h1>El peaje del IUSIF está en el calendario</h1>
<p>Por qué limpiar utilidades al 10% puede costar más si la plata pasa por varias sociedades en el mismo año.</p>
<div class="f">FELIPESILVALANDEROS.CL · ENLACE EN MI PERFIL</div>
</body></html>"""
open('/tmp/story.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file:///tmp/story.html"); pg.wait_for_timeout(300)
    pg.screenshot(path="/home/claude/work/historia-iusif.png"); b.close()
