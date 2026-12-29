#!/usr/bin/env python3
"""Pasa /planes al rediseño de dic-2026 (css/portada.css + css/interior.css).

El aviso de Políticas Comerciales queda siempre a la vista junto a cada precio. Se corre una vez.
"""
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
P = R / "planes.html"
s = P.read_text(encoding="utf-8")
if "/css/interior.css" in s:
    raise SystemExit("ya está pasada")
inicio = (R / "index.html").read_text(encoding="utf-8")
g = lambda pat, t, n=1: re.search(pat, t, re.S).group(n).strip()
plano = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()

s = re.sub(r"<style\b.*?</style>\s*", "", s, flags=re.S)
s = s.replace('<link rel="stylesheet" href="/css/panos.css">',
              '<link rel="stylesheet" href="/css/portada.css">\n<link rel="stylesheet" href="/css/interior.css">')
cab, cuerpo = s.split("<body>", 1)
gtm = g(r"(<noscript>.*?</noscript>)", cuerpo)
header = re.search(r'<header class="top">.*?</header>', inicio, re.S).group(0).replace('<a href="/planes">', '<a href="/planes" aria-current="page">')
fija = re.search(r'<div class="fija".*?</div>', inicio, re.S).group(0)
pie = re.search(r'<footer class="pie">.*?</footer>', inicio, re.S).group(0)
pie = re.sub(r"(<div class=\"in\"><div><img[^>]*>)<p>.*?</p>", r"\1<p>" + g(r"footer-tagline..(.*?)</p>", cuerpo) + "</p>", pie, count=1, flags=re.S)

out = ["\n" + gtm, header, "<main>",
       f'<section class="ti"><p class="nota">{g(r"page-pretitle-light..(.*?)</span>", cuerpo)}</p><h1>{plano(g(r"<h1[^>]*>(.*?)</h1>", cuerpo))}</h1>'
       f'<p class="lead">{g(r"page-sub-light..(.*?)</p>", cuerpo)}</p></section>']

prog = g(r'(<section class="programa".*?</section>)', cuerpo)
lis = "".join(re.findall(r"<li>.*?</li>", prog, re.S))
foto = g(r"(<picture>.*?</picture>)", prog).replace("<img ", '<img class="g" ')
out.append(f'<section class="ev inc" id="que-incluye"><div class="d"><h2>{g(r"<h2[^>]*>(.*?)</h2>", prog)}</h2><ul>{lis}</ul>'
           f'<a class="btn" href="/evaluacion">Agenda tu hora.</a></div>{foto}</section>')

def plan(c):
    pid = g(r"openModal\('(.*?)'", c)
    nivel = g(r'plan-tier[^"]*">(.*?)</span>', c)
    sello = re.search(r'plan-badge">(.*?)</span>', c)
    if sello and sello.group(1) not in nivel:
        nivel += " · " + sello.group(1)
    etapas = "".join(f'<div><b>{t}</b><ul>' + "".join(f"<li>{i}</li>" for i in re.findall(r'stage-item">(.*?)</span>', x, re.S)) + "</ul></div>"
                     for t, x in re.findall(r'stage-title">(.*?)</span>\s*<div class="stage-list">(.*?)</div>', c, re.S))
    ver = re.search(r"Ver (?:opciones|detalles(?: del plan)?)", c)
    ver = ver.group(0) if ver else "Ver detalles del plan"
    aviso = g(r'(<span class="aviso-politicas".*?</a></span>)', c)
    return (f'<article class="pl" id="{pid}"><div class="pc"><h3>{plano(g(r"<h3[^>]*>(.*?)</h3>", c))}</h3>'
            f'<p class="precio">{plano(g(r"plan-price[^>]*>(.*?)</div>", c)).replace("$ ", "$")}</p></div>'
            f'<p class="ses">{g(r"plan-sessions[^>]*>(.*?)</span>", c)}</p>{aviso}'
            f'<details><summary>Qué incluye</summary><div><p class="nota">{nivel}</p><p>{g(r"plan-desc[^>]*>(.*?)</p>", c)}</p><div class="et">{etapas}</div>'
            f'<button type="button" class="link" onclick="openModal(\'{pid}\', this)">{ver}</button></div></details></article>')

cortes = re.split(r'(?=<div class="sec-(?:light|dark|mid)[ "])', cuerpo.split("<!-- ══ MODAL")[0])[1:]
for n, c in enumerate(cortes[:5]):
    h2 = plano(g(r"<h2[^>]*>(.*?)</h2>", c))
    fila = g(r'(<div class="cta-row.*?</a>)', c)
    cards = re.split(r'(?=<div class="plan-card)', c)[1:]
    cards[-1] = cards[-1].split('<div class="cta-row')[0]
    out.append(f'<section class="fa pls{" osc" if n == 1 else ""}"><div class="fh"><p class="nota">{plano(g(r"cat-tag[^>]*>(.*?)</span>", c))}</p><h2>{h2}</h2></div>'
               f'<div><p class="fd">{g(r"sec-desc[^>]*>(.*?)</p>", c)}</p>' + "".join(map(plan, cards)) +
               f'<p class="cr">{g(r"<p[^>]*>(.*?)</p>", fila)} <a class="link" href="/evaluacion">Agenda tu hora</a></p></div></section>')

c = cortes[5]
tabla = g(r"(<table.*?</table>)", c)
aviso = g(r'(<span class="aviso-politicas".*?</a></span>)', c)
fila = g(r'(<div class="cta-row.*?</a>)', c)
out.append(f'<section class="cmp"><details><summary><h2>{plano(g(r"<h2[^>]*>(.*?)</h2>", c))}</h2><span class="nota">{plano(g(r"cat-tag[^>]*>(.*?)</span>", c))}</span></summary>'
           f'<p>{g(r"sec-desc[^>]*>(.*?)</p>", c)}</p><div class="tb" tabindex="0" role="region" aria-label="Comparación de los planes">{tabla}</div>{aviso}'
           f'<p class="cr">{g(r"<p[^>]*>(.*?)</p>", fila)} <a class="link" href="/evaluacion">Agenda tu hora</a></p></details></section>')

faq = g(r'(<section class="aeo-faq" id="faq">.*?</section>)', cuerpo)
qs = re.findall(r"<details>.*?</details>", faq, re.S)
out.append('<section class="pr fin" id="faq"><h2>Preguntas frecuentes</h2><div><div class="faq">' + "".join(qs[:4])
           + '<details class="resto"><summary>Más preguntas</summary>' + "".join(qs[4:]) + "</details></div>"
           + g(r'(<p class="aeo-eeat">.*?</p>)', faq).replace("aeo-eeat", "revisado") + "</div></section>\n</main>")
out += [pie, fija]
out.append(g(r'(<div class="modal-overlay".*?)<!-- ══ FOOTER', cuerpo).replace('<div class="modal" id="modalContent">', '<div class="modal" id="modalContent" role="dialog" aria-modal="true" aria-labelledby="mName">')
           .replace('onclick="closeModalDirect()">', 'onclick="closeModalDirect()" aria-label="Cerrar">'))
js = cuerpo[cuerpo.index("<script>"):cuerpo.rindex("</script>") + 9]
a, b = js.index("/* ── Session counter"), js.index("</script>")
out += [js[:a].rstrip() + "\n" + js[b:], "</body>\n</html>\n"]
P.write_text(cab + "<body>" + "\n".join(out), encoding="utf-8")
