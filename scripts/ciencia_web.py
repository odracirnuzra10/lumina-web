#!/usr/bin/env python3
"""Línea de los posts en la web (dic-2026): foto completa y, al lado, la ciencia difuminada en negro piano.

No toca títulos, enlaces, metas ni datos estructurados. Se puede correr otra vez: rehace las figuras.
Correr después de consulta_interiores.py. Para sumar una página, agrégala a GUIAS.
"""
import re
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent
LINK = '<link rel="stylesheet" href="/css/ciencia.css">'
# imagen: (texto alternativo, nombre, qué explica)
C = {
 'colageno': ('Fibra de colágeno, tres hebras enrolladas', 'Colágeno', 'Le da firmeza a tu piel.'),
 'fibras': ('Red de fibras de colágeno que se va soltando', 'Red de colágeno', 'Sostiene la piel y se suelta con los años.'),
 'fibras-h': ('Red de fibras de colágeno que se va soltando', 'Red de colágeno', 'Sostiene la piel y se suelta con los años.'),
 'fibroblasto': ('Fibroblasto, la célula que fabrica el colágeno', 'Fibroblasto', 'La célula que fabrica tu colágeno.'),
 'fibroblasto-v': ('Fibroblasto, la célula que fabrica el colágeno', 'Fibroblasto', 'La célula que fabrica tu colágeno.'),
 'grasa': ('Grasa bajo la piel', 'Grasa', 'Está bajo la piel y da soporte.'),
 'uv': ('Manchas de pigmento en la piel vistas con luz UV', 'Pigmento', 'Así se ve con luz UV.'),
 'poros': ('Superficie de la piel vista con luz polarizada', 'Superficie', 'Tu piel con luz polarizada.'),
 'parpado': ('Corte de piel delgada', 'Piel delgada', 'La del párpado es la más fina del rostro.'),
 'adn': ('Hebra de ADN', 'ADN', 'De ahí salen los polinucleótidos.'),
 'agujas': ('Microagujas que llevan calor a la dermis', 'Microagujas', 'Llevan calor a la dermis.'),
 'agua-v': ('Molécula de ácido hialurónico que retiene agua', 'Agua', 'Lo que retiene una piel hidratada.'),
 'nervio': ('Señal que pasa del nervio al músculo', 'Nervio y músculo', 'La señal que marca el gesto.'),
}
def ci(k, r=1, extra='', prio=False, tag='span'):
    a, n, t = C[k]; w, h = Image.open(R / f'img/panos/ciencia-{k}.webp').size
    car = 'decoding="async"' if prio else 'loading="lazy" decoding="async"'
    return f'<{tag} class="ci r{r}"{extra}><img src="/img/panos/ciencia-{k}.webp" alt="{a}" width="{w}" height="{h}" {car}><span class="cx"><b>{n}</b> <span>{t}</span><small>Imagen ilustrativa</small></span></{tag}>'
GUIAS = {
 'endojiwoo': ('fibroblasto-v', 4), 'endolaser-facial': ('adn', 1), 'endojiwoo-vs-bioestimuladores-inyectables': ('fibroblasto-v', 5),
 'endolaser-vs-hifu': ('fibras', 3), 'hifu-facial': ('fibras', 1), 'radiofrecuencia-facial': ('agujas', 7),
 'lifting-facial-coreano': ('colageno', 4), 'lifting-coreano-vs-hilos-tensores': ('colageno', 7),
 'lifting-sin-cirugia-vs-lifting-quirurgico': ('grasa', 1), 'flacidez-facial': ('colageno', 8), 'papada-sin-cirugia': ('grasa', 7),
 'ojeras-tratamiento-sin-cirugia': ('parpado', 1), 'manchas-faciales-despigmentacion': ('uv', 5), 'preguntas-frecuentes': ('uv', 7),
 'blog/lifting-facial-coreano-chile': ('fibras', 5),
}
def enlaza(s):
    if LINK in s: return s
    i = [m.end() for m in re.finditer(r'<link rel="stylesheet" href="/css/(?:portada|interior|aeo)\.css">', s)][-1]
    return s[:i] + LINK + s[i:]
def duo(fig, k, r, prio=False):
    """mete la foto en su bloque recto y le pone la ciencia al lado"""
    fig = re.sub(r'<span class="ci.*(?=</figure>)', '', fig, flags=re.S).replace('<span class="ft">', '').replace('</span></figure>', '</figure>').replace(' duo"', '"', 1)
    img = re.search(r'<img[^>]*>', fig).group(0)
    fig = fig.replace(img, f'<span class="ft">{img}</span>{ci(k, r, prio=prio)}')
    return re.sub(r'class="([^"]*)"', r'class="\1 duo"', fig, count=1)
APIL = {'preguntas-frecuentes'}  # foto arriba y ciencia abajo, para que el equipo se vea completo
def guias():
    for p, (k, r) in GUIAS.items():
        f = R / p / 'index.html'; s = f.read_text(encoding='utf8')
        s, n = re.subn(r'<figure class="hf.*?</figure>', lambda m: duo(m.group(0).replace(' apil', ''), k, r, True).replace(' duo"', ' duo apil"' if p in APIL else ' duo"', 1), s, count=1, flags=re.S); assert n, p
        f.write_text(enlaza(s), encoding='utf8')
if __name__ == '__main__':
    guias(); print(len(GUIAS), 'guías')
