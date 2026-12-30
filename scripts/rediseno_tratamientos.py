#!/usr/bin/env python3
"""Pasa /tratamientos al rediseño de dic-2026 (css/portada.css + css/interior.css).

Solo cambia la estructura: textos, enlaces, metas y JSON-LD quedan iguales. Se corre una vez.
"""
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
P = R / "tratamientos" / "index.html"
s = P.read_text(encoding="utf-8")
if "/css/interior.css" in s:
    raise SystemExit("ya está pasada")
inicio = (R / "index.html").read_text(encoding="utf-8")

cabecera = re.search(r'<header class="top">.*?</header>', inicio, re.S).group(0)
cabecera = cabecera.replace('<a href="/tratamientos">', '<a href="/tratamientos" aria-current="page">')
fija = re.search(r'<div class="fija".*?</div>', inicio, re.S).group(0)

g = lambda pat, t, n=1: re.search(pat, t, re.S).group(n).strip()
plano = lambda t: re.sub(r"\s+", " ", re.sub(r"</?(?:em|br)\b[^>]*>", " ", t)).strip().replace(" .", ".")

# estilos viejos fuera
s = re.sub(r"<style>.*?</style>\s*", "", s, flags=re.S)
s = s.replace('<link rel="stylesheet" href="/css/panos.css">',
              '<link rel="stylesheet" href="/css/portada.css">\n<link rel="stylesheet" href="/css/interior.css">')
cab, cuerpo = s.split("<body>", 1)

hero = g(r'(<section class="hero">.*?</section>)', cuerpo)
nums = re.findall(r'class="num">(.*?)</span>\s*<span class="lbl">(.*?)</span>', hero, re.S)
prof = [plano(x) for x in re.findall(r'class="tier-pill[^"]*">(.*?)</span>\s*(?=<span class="tier-pill|</div>)', hero, re.S)]
intro = g(r'(<section class="intro-band">.*?</section>)', cuerpo)
ps = re.findall(r"<p>(.*?)</p>", intro, re.S)

out = ["\n", cabecera, "\n<main>",
       f'<section class="ti"><p class="nota">{g(r"hero-eyebrow..(.*?)</span>", hero)}</p>'
       f'<h1>{plano(g(r"<h1[^>]*>(.*?)</h1>", hero))}</h1>'
       '<p class="cif">' + " ".join(f"<span><b>{a}</b> {b}</span>" for a, b in nums) + "</p></section>",
       f'<section class="nt"><h2>{plano(g(r"<h2>(.*?)</h2>", intro))}</h2><div>'
       f'<p>{ps[1]}</p><a class="link" href="/planes">Ver los 10 planes</a>'
       '<details class="masb"><summary>Leer más sobre el catálogo</summary>'
       + g(r'(<p class="answer-first".*?</p>)', hero) + g(r'(<p class="hero-sub">.*?</p>)', hero) + f"<p>{ps[0]}</p></details></div></section>"]

for n, f in enumerate(re.findall(r'<section class="family.*?</section>', cuerpo, re.S)):
    fid = g(r'id="(.*?)"', f)
    nivel = g(r"</span>\s*([^<]*?)</span>", f[f.index("tier-pill"):])
    filas = ""
    for a in re.findall(r"<article.*?</article>", f, re.S):
        nombre = g(r"<h3[^>]*>(.*?)</h3>", a)
        m = re.match(r'<a href="(.*?)">(.*?)</a>', nombre)
        guia = f'<a class="link" href="{m.group(1)}">{m.group(2)}</a>' if m else ""
        filas += (f'<details><summary><h3>{m.group(2) if m else nombre}</h3><span>{g(r"tcard-sub..(.*?)</p>", a)}</span></summary>'
                  f'<div><p class="nota">{g(r"tcard-eyebrow..(.*?)</span>", a)}</p><p>{g(r"tcard-body..(.*?)</p>", a)}</p>'
                  f'{g(r"(<dl.*?</dl>)", a)}{guia}</div></details>')
    filas = re.sub(r' class="tcard-[^"]*"', "", filas)
    oscuro = " osc" if n == 2 else ""
    out.append(f'<section class="fa{oscuro}" id="{fid}"><div class="fh"><p class="nota">{g(r"family-marker..(.*?)</div>", f)}</p>'
               f'<h2>{plano(g(r"<h2[^>]*>(.*?)</h2>", f))}</h2><p class="nota">{nivel}</p></div>'
               f'<div><p class="fd">{g(r"family-desc..(.*?)</p>", f)}</p><div class="fam">{filas}</div></div></section>')

cta = g(r'(<section class="cta-final">.*?</section>)', cuerpo)
guias = g(r'(<section class="aeo-faq aeo-guias".*?</section>)', cuerpo)
faq = g(r'(<section class="aeo-faq" id="faq">.*?</section>)', cuerpo)
qs = re.findall(r"<details>.*?</details>", faq, re.S)
out.append('<section class="pr" id="faq"><h2>Preguntas frecuentes</h2><div><div class="faq">' + "".join(qs[:4])
           + '<details class="resto"><summary>Más preguntas</summary>' + "".join(qs[4:]) + "</details></div>"
           + g(r'(<p class="aeo-eeat">.*?</p>)', faq).replace("aeo-eeat", "revisado") + "</div></section>")
gi = re.sub(r'^<section[^>]*><h2[^>]*>.*?</h2>', "", guias, flags=re.S).replace("</section>", "")
out.append('<section class="gu" id="guias"><details><summary><h2>Guías de tratamientos faciales</h2></summary><div>' + gi + "</div></details></section>\n</main>")
out.append(f'<section class="ce"><div class="ct"><p class="nota">{g(r"cta-final-eyebrow..(.*?)</span>", cta)}</p>'
           f'<h2>{plano(g(r"<h2>(.*?)</h2>", cta))}</h2><p class="lead">{g(r"<p>(.*?)</p>", cta)}</p>'
           '<a class="btn" href="/evaluacion">Agenda tu hora</a><a class="link" href="/planes">Ver los 10 planes</a></div></section>')

pie = re.search(r'<footer class="pie">.*?</footer>', inicio, re.S).group(0)
lema = g(r"footer-tagline..(.*?)</p>", cuerpo)
pie = re.sub(r"(<div class=\"in\"><div><img[^>]*>)<p>.*?</p>", rf"\1<p>{lema}</p>", pie, count=1, flags=re.S)
out += [pie, fija, "</body>\n</html>\n"]
P.write_text(cab + "<body>" + "\n".join(out), encoding="utf-8")
