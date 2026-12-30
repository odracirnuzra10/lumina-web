#!/usr/bin/env python3
"""Pone el logo y el favicon elegidos el 29-dic-2026 en todas las páginas.

Solo cambia imágenes de marca, íconos de pestaña e imagen para compartir.
No toca textos, títulos, enlaces ni datos estructurados.
"""
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
N, B = '/img/lumina-logo-negro.svg', '/img/lumina-logo-blanco.svg'
ICONOS = '''<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">'''
COMPARTIR = '/img/lumina-compartir.jpg'
LUZ = 'M12 0Q26.4 18 12 36Q-2.4 18 12 0Z'
DESTELLO = 'M12 0C12.8 10 14 12 24 18C14 24 12.8 26 12 36C11.2 26 10 24 0 18C10 12 11.2 10 12 0Z'


def cambia(s):
    s = s.replace('/img/panos/logo-negro.webp" alt="Lumina, clínica facial coreana" width="110" height="53"',
                  N + '" alt="Lumina, clínica facial coreana" width="120" height="29"')
    s = s.replace('/img/panos/logo-blanco.webp" alt="Lumina" width="150" height="72"',
                  B + '" alt="Lumina" width="150" height="36"')
    s = s.replace('/img/panos/logo-negro.webp" alt="Lumina, clínica facial coreana" width="520" height="249"',
                  N + '" alt="Lumina, clínica facial coreana" width="136" height="33"')
    s = s.replace('/img/panos/logo-blanco.webp" alt="Lumina" width="520" height="249"',
                  B + '" alt="Lumina" width="160" height="39"')
    s = s.replace('/evaluacion/img/logo.webp" alt="Lumina" width="2048" height="1014" decoding="async" style="max-height: 85px; width: auto;',
                  B + '" alt="Lumina" width="172" height="42" decoding="async" style="width: 172px; height: auto;')
    s = s.replace('/evaluacion/img/logo.webp" alt="Lumina" width="2048" height="1014" decoding="async" style="max-height: 48px; width: auto;',
                  B + '" alt="Lumina" width="112" height="27" decoding="async" style="width: 112px; height: auto;')
    s = s.replace(DESTELLO, LUZ)
    s = re.sub(r'((?:og|twitter):image" content="https://www\.protocololumina\.cl)/img/hero-endojiwoo\.webp', r'\1' + COMPARTIR, s)
    pat = r'[ \t]*<link rel="(?:icon|apple-touch-icon|manifest)"[^>]*>\n?'
    m = re.search(pat, s)
    if m and ICONOS not in s:
        i = m.start()
        s = re.sub(pat, '', s)
        s = s[:i] + ICONOS + '\n' + s[i:]
    return s


if __name__ == '__main__':
    for f in [*R.rglob('*.html'), R / 'scripts/aeo_template.py']:
        if 'capacitacion' in f.parts or '.git' in f.parts:
            continue
        a = f.read_text(encoding='utf8')
        b = cambia(a)
        if a != b:
            f.write_text(b, encoding='utf8')
            print(f.relative_to(R))
