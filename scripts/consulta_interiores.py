#!/usr/bin/env python3
"""Pone la foto de cabecera de las páginas interiores (línea «La consulta», dic-2026).

No toca textos, enlaces, metas ni datos estructurados: solo agrega una figura al
encabezado. Se puede correr otra vez; reemplaza la figura anterior.
Para sumar una página, agrégala a FOTOS con (imagen, alt, tipo): «maq» para un
equipo sobre negro piano, «foto» para una fotografía. El tercer dato puede llevar el encuadre.
"""
import re, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent
EV = ('panos/evaluacion-lumina', 'Evaluación facial en Lumina', 'foto', '50% 40%')
CONSULTA = ('panos/consulta-n', 'Tratamiento facial en Lumina, con el equipo sobre la mejilla', 'foto', '88% 50%')
FIRMEZA = ('panos/firmeza', 'Revisión de la firmeza de la piel en Lumina', 'foto', '50% 45%')
ROSTRO = ('panos/rostro-c', 'Rostro de una paciente durante la evaluación en Lumina', 'foto', '60% 60%')
PIEL1 = ('panos/piel-1', 'Paciente de Lumina durante un tratamiento facial', 'foto', '50% 75%')
PIEL2 = ('panos/piel-2', 'Paciente de Lumina durante un tratamiento facial', 'foto', '50% 75%')
AN = ('panos/analizador-c', 'Analizador facial en Lumina Vitacura', 'foto', '40% 50%')
def maq(n, t): return (f'panos/eq-{n}-n', f'Equipo {t}', 'maq', '')
JI = maq('endojiwoo', 'EndoJiwoo')
FOTOS = {
 'endojiwoo': JI, 'endolaser-facial': PIEL1, 'endojiwoo-vs-bioestimuladores-inyectables': JI,
 'endolaser-vs-hifu': JI, 'hifu-facial': maq('skinwave-max', 'Skin Wave Max'), 'radiofrecuencia-facial': maq('rejuveskin', 'RejuveSkin'),
 'lifting-facial-coreano': CONSULTA, 'lifting-coreano-vs-hilos-tensores': maq('skinwave-max', 'Skin Wave Max'),
 'lifting-sin-cirugia-vs-lifting-quirurgico': ('panos/mandibula-ev', 'Revisión del contorno de la mandíbula en Lumina', 'foto', '50% 50%'),
 'blog': maq('kimi-face', 'Kimi Face'), 'blog/lifting-facial-coreano-chile': FIRMEZA,
 'flacidez-facial': ROSTRO, 'papada-sin-cirugia': ('panos/papada-ev', 'Revisión de la papada en la evaluación de Lumina', 'foto', '50% 50%'),
 'ojeras-tratamiento-sin-cirugia': ROSTRO[:3] + ('70% 35%',),
 'manchas-faciales-despigmentacion': PIEL2, 'seguridad-contraindicaciones': FIRMEZA, 'preguntas-frecuentes': AN,
 'clinica-facial-vitacura': ('panos/pasillo', 'Pasillo de la sede Vitacura, con vista al jardín interior', 'foto', '50% 70%'),
 'clinica-facial-concon': ('panos/concon', 'Sede Concón, con vista a las dunas', 'foto', '50% 40%'),
 'clinica-facial-los-angeles': EV,
 'equipo': ('panos/pasillo', 'Pasillo de la sede Vitacura de Lumina', 'foto', '50% 70%'),
 'opiniones': ('panos/ana-c', 'Ana María Rosales, paciente de Lumina', 'foto', '50% 25%'),
}
for pag, (img, alt, tipo, enc) in FOTOS.items():
    f = R / pag / 'index.html'; s = f.read_text(encoding='utf8')
    s = re.sub(r'\n?    <figure class="hf.*?</figure>', '', s, flags=re.S)
    w, h = Image.open(R / 'img' / f'{img}.webp').size
    m = R / 'img' / f'{img}-m.webp'
    ss = f' srcset="/img/{img}-m.webp {Image.open(m).size[0]}w, /img/{img}.webp {w}w" sizes="(max-width:900px) 100vw, 44vw"' if m.exists() else ''
    st = f' style="object-position:{enc}"' if enc else ''
    fig = f'\n    <figure class="hf {tipo}"><img src="/img/{img}.webp"{ss} alt="{alt}" width="{w}" height="{h}"{st} fetchpriority="high" decoding="async"></figure>'
    s, n = re.subn(r'(<header class="hero-aeo[^"]*">)', lambda x: x.group(1) + fig, s, count=1)
    assert n == 1, pag
    f.write_text(s, encoding='utf8')
print(len(FOTOS), 'páginas')
