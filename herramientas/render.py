import re, sys, html
from pathlib import Path
from playwright.sync_api import sync_playwright
from carruseles import CARRUSELES

F = Path("/home/claude/work/node_modules/@fontsource")
OUT = Path("/home/claude/work/out"); OUT.mkdir(exist_ok=True)

def ff(name, path, style="normal", weight=400):
    return f"@font-face{{font-family:'{name}';src:url('file://{path}');font-style:{style};font-weight:{weight};}}"

FONTS = "".join([
    ff("Display", F/"instrument-serif/files/instrument-serif-latin-400-normal.woff2"),
    ff("Display", F/"instrument-serif/files/instrument-serif-latin-ext-400-normal.woff2"),
    ff("Serif", F/"newsreader/files/newsreader-latin-400-italic.woff2", "italic"),
    ff("Serif", F/"newsreader/files/newsreader-latin-ext-400-italic.woff2", "italic"),
    ff("Sans", F/"ibm-plex-sans-condensed/files/ibm-plex-sans-condensed-latin-500-normal.woff2", weight=500),
    ff("Sans", F/"ibm-plex-sans-condensed/files/ibm-plex-sans-condensed-latin-ext-500-normal.woff2", weight=500),
])

TEMAS = {
    "papel": dict(bg="#f4ece0", ink="#1c1b19", soft="#5d5a53", acc="#a8812f", hl="#e8c98a", chip="#a8812f", chip2="#1c1b19", chipink="#f4ece0"),
    "noche": dict(bg="#0f1424", ink="#e9dcb8", soft="#b9b3a3", acc="#d4b16a", hl="rgba(212,177,106,.38)", chip="#d4b16a", chip2="#d4b16a", chipink="#0f1424"),
}

def marca(t):
    t = html.escape(t)
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', t)

def url_nowrap(t):
    return re.sub(r'(felipesilvalanderos\.cl\S*)', r'<span style="white-space:nowrap">\1</span>', t)

def pagina(c, i, n, lam):
    chip, titulo, sub = lam
    T = TEMAS[c["tema"]]
    portada = i == 1
    size = 112 if portada else 86
    if len(re.sub(r"\[\[|\]\]", "", titulo)) > 70: size -= 14
    chipcol = T["chip"] if i % 2 == 0 else T["chip2"]
    chip_html = f'<div class="chip" style="background:{chipcol}">{html.escape(chip)}</div>' if chip else ""
    desliza = '<span class="acc">DESLIZA →</span>' if i < n else ""
    return f"""<html><head><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{T['bg']};color:{T['ink']};position:relative;overflow:hidden}}
.top,.bot{{position:absolute;left:90px;right:90px;font-family:Sans;font-weight:500;font-size:25px;letter-spacing:3px;display:flex;justify-content:space-between}}
.top{{top:120px;color:{T['acc']}}} .bot{{bottom:110px;color:{T['soft']}}} .acc{{color:{T['acc']}}}
.mid{{position:absolute;left:90px;right:90px;top:50%;transform:translateY(-50%)}}
.chip{{display:inline-block;font-family:Sans;font-weight:500;font-size:25px;letter-spacing:2.5px;color:{T['chipink']};padding:12px 18px 10px;border-radius:4px;margin-bottom:36px}}
h1{{font-family:Display;font-weight:400;font-size:{size}px;line-height:1.08;letter-spacing:-.5px}}
.hl{{background:linear-gradient(transparent 58%, {T['hl']} 58%, {T['hl']} 92%, transparent 92%)}}
p{{font-family:Serif;font-style:italic;font-size:40px;line-height:1.38;color:{T['soft']};margin-top:44px}}
</style></head><body>
<div class="top"><span>{html.escape(c['cabecera'])}</span><span>{i}/{n}</span></div>
<div class="mid">{chip_html}<h1>{marca(titulo)}</h1><p>{url_nowrap(html.escape(sub))}</p></div>
<div class="bot"><span>FELIPE SILVA LANDEROS · ABOGADO</span>{desliza}</div>
</body></html>"""

def main(nombres):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for nombre in nombres:
            c = CARRUSELES[nombre]; n = len(c["laminas"])
            for i, lam in enumerate(c["laminas"], 1):
                f = OUT / f"{nombre}-{i}.html"; f.write_text(pagina(c, i, n, lam))
                pg.goto(f"file://{f}"); pg.wait_for_timeout(150)
                pg.screenshot(path=str(OUT / f"{nombre}-{i}.png"))
                f.unlink()
        b.close()

if __name__ == "__main__":
    main(sys.argv[1:] or list(CARRUSELES))
