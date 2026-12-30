#!/usr/bin/env python3
"""Pone la foto de cabecera de las páginas interiores (línea «La consulta», dic-2026).

No toca textos, enlaces, metas ni datos estructurados: solo agrega una figura al
encabezado. Se puede correr otra vez; reemplaza la figura anterior.
Para sumar una página, agrégala a FOTOS con (imagen, alt, tipo): «maq» para un
equipo sobre gris, «foto» para una fotografía. El tercer dato puede llevar el encuadre.
"""
import re, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent
EV = ('panos/evaluacion-lumina', 'Evaluación facial en Lumina', 'foto', '50% 40%')
MANO = ('panos/tratamiento-lumina', 'Tratamiento facial en Lumina, con el equipo sobre la mejilla', 'foto', '60% 70%')
ROSTRO = ('panos/rostro', 'Rostro de una paciente durante la evaluación en Lumina', 'foto', '60% 60%')
AN = ('panos/analizador', 'Analizador facial en Lumina Vitacura', 'foto', '40% 40%')
def maq(n, t): return (f'panos/eq-{n}', f'Equipo {t}', 'maq', '')
JI, HI = maq('endojiwoo', 'EndoJiwoo'), maq('cuky-hifu', 'Cuky HIFU')
FOTOS = {
 'endojiwoo': JI, 'endolaser-facial': MANO, 'endojiwoo-vs-bioestimuladores-inyectables': JI,
 'endolaser-vs-hifu': JI, 'hifu-facial': HI, 'radiofrecuencia-facial': maq('rejuveskin', 'RejuveSkin'),
 'lifting-facial-coreano': MANO, 'lifting-coreano-vs-hilos-tensores': maq('skinwave-max', 'Skin Wave Max'),
 'lifting-sin-cirugia-vs-lifting-quirurgico': EV, 'blog': maq('kimi-face', 'Kimi Face'), 'blog/lifting-facial-coreano-chile': MANO,
 'flacidez-facial': ROSTRO, 'papada-sin-cirugia': ROSTRO[:3] + ('70% 90%',), 'ojeras-tratamiento-sin-cirugia': ROSTRO[:3] + ('70% 35%',),
 'manchas-faciales-despigmentacion': AN, 'seguridad-contraindicaciones': EV, 'preguntas-frecuentes': EV,
 'clinica-facial-vitacura': ('panos/pasillo', 'Pasillo de la sede Vitacura, con vista al jardín interior', 'foto', '50% 70%'),
 'clinica-facial-concon': ('panos/concon', 'Sede Concón, con vista a las dunas', 'foto', '50% 40%'),
 'clinica-facial-los-angeles': EV,
 'equipo': ('panos/pasillo', 'Pasillo de la sede Vitacura de Lumina', 'foto', '50% 70%'),
 'opiniones': ('panos/ana-abierta', 'Ana María Rosales, paciente de Lumina', 'foto', '50% 25%'),
}
for pag, (img, alt, tipo, enc) in FOTOS.items():
    f = R / pag / 'index.html'; s = f.read_text(encoding='utf8')
    s = re.sub(r'\n?    <figure class="hf.*?</figure>', '', s, flags=re.S)
    w, h = Image.open(R / 'img' / f'{img}.webp').size
    m = R / 'img' / f'{img}-m.webp'
    ss = f' srcset="/img/{img}-m.webp {Image.open(m).size[0]}w, /img/{img}.webp {w}w" sizes="(max-width:900px) 100vw, 44vw"' if m.exists() else ''
    st = f' style="object-position:{enc}"' if enc else ''
    fig = f'\n    <figure class="hf {tipo}"><img src="/img/{img}.webp"{ss} alt="{alt}" width="{w}" height="{h}"{st} fetchpriority="high" decoding="async"></figure>'
    s, n = re.subn(r'(<header class="hero-aeo">)', lambda x: x.group(1) + fig, s, count=1)
    assert n == 1, pag
    f.write_text(s, encoding='utf8')
print(len(FOTOS), 'páginas')
