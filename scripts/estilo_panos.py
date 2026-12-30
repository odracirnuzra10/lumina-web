#!/usr/bin/env python3
"""Estilo «Paños» (dic-2026) para las páginas que no son la portada.

Cambia fuentes, logo y paleta en los HTML ya publicados. No toca textos, títulos,
JSON-LD, enlaces, eventos ni scripts. Es idempotente: correrlo dos veces no cambia nada.
Correrlo después de regenerar páginas:  python3 scripts/estilo_panos.py

La portada (index.html + css/inicio.css) ya nació con este estilo. /evaluacion usa solo
los colores, para no mover el alto de sus pasos. /capacitacion es interna y no se toca.
"""
import pathlib
import re
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FUENTES = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
           '<link href="https://fonts.googleapis.com/css2?family=Gothic+A1:wght@400;500;600'
           '&family=Gowun+Batang&display=swap" rel="stylesheet">')
LOGO = ('<img src="/img/lumina-logo-negro.svg" alt="Lumina, clínica facial coreana" '
        'width="120" height="29">')
LOGO_BLANCO = '<img src="/img/lumina-logo-blanco.svg" alt="Lumina" width="150" height="36" loading="lazy">'
PROPIAS = ['planes.html', 'resultados.html', 'tratamientos/index.html', 'franquicia/index.html']
FUERA = {'index.html', 'evaluacion/index.html', 'capacitacion/index.html'}

HEX = {
    'E8B4B8': 'E9BFB2', 'C48B90': 'A85B4D', 'F2CDD0': 'F1DAD3', '8E4F55': '8A4336',
    '96585E': '8A4336', 'B4767E': 'A85B4D', '0E0E0E': '2A3A63', '141414': '1B2235',
    '161616': '33446F', '1C1A1A': '22305A', 'F0EEE9': 'F3F5F9', 'FBF6F4': 'FFFFFF',
    'FAF7F4': 'FFFFFF', 'FFFDFC': 'FFFFFF', 'F8F1EE': 'F4F6F8', 'F4EEEB': 'F1F4F6',
    '1E1818': '1B2235', '2E7D52': 'A3202F', '246B44': '7F1522', 'F0EBE3': '1B2235',
    'B08D57': '8FAE9F', '7E6231': '3F6353', 'F5EFE4': 'EEF3F0',
}
RGB = {
    '30,24,24': '27,34,53', '196,139,144': '27,34,53', '232,180,184': '233,191,178',
    '240,238,233': '236,240,247', '251,246,244': '255,255,255', '14,14,14': '255,255,255',
    '76,175,125': '27,34,53',
}


def colores(css):
    css = re.sub(r'(#|%23)([0-9A-Fa-f]{6})\b',
                 lambda m: m[1] + HEX.get(m[2].upper(), m[2]), css)
    for a, b in RGB.items():
        css = re.sub(r'rgba\(\s*' + r'\s*,\s*'.join(a.split(',')) + r'\s*,', f'rgba({b},', css)
    return css.replace("'Playfair Display'", "'Gowun Batang'").replace("'Sora'", "'Gothic A1'")


def fuentes(html):
    html = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=Playfair[^>]*>',
                  lambda m: FUENTES, html)
    if 'family=Gowun+Batang' not in html:   # páginas que nunca pidieron sus fuentes
        html = html.replace('<link rel="stylesheet" href="/css/aeo.css">',
                            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                            + FUENTES + '\n<link rel="stylesheet" href="/css/aeo.css">', 1)
    return html


def compartida(html):
    html = html.replace('<a class="logo" href="/">lumina<span>CLÍNICA FACIAL COREANA</span></a>',
                        f'<a class="logo" href="/">{LOGO}</a>')
    return html.replace('<div class="foot-brand">lumina</div>',
                        f'<div class="foot-brand">{LOGO_BLANCO}</div>')


def propia(html):
    if '/css/panos.css' in html:
        return html
    cab, cuerpo = html.split('<body', 1)
    cab = re.sub(r'(<style>)(.*?)(</style>)', lambda m: m[1] + colores(m[2]) + m[3], cab, flags=re.S)
    cab = cab.rstrip()
    assert cab.endswith('</head>')
    cab = cab[:-len('</head>')] + '<link rel="stylesheet" href="/css/panos.css">\n</head>\n'
    partes = re.split(r'(<script\b.*?</script>)', cuerpo, flags=re.S)
    partes[::2] = [colores(p) for p in partes[::2]]
    cuerpo = ''.join(partes)
    # logo: una sola imagen en la cabecera (siempre blanca) y otra en el pie
    n = 0

    def logo(m):
        nonlocal n
        n += 1
        return LOGO if n == 1 else ('' if 'class="logo-light"' in m[0] else LOGO_BLANCO)
    cuerpo = re.sub(r'(?:<!-- LOGO [^>]*-->\s*)?<svg[^>]*viewBox="0 0 (?:360 186|260 72|360 116)".*?</svg>\s*',
                    logo, cuerpo, flags=re.S)
    return cab + '<body' + cuerpo


def main():
    lista = subprocess.run(['git', 'ls-files', '*.html'], cwd=RAIZ, capture_output=True, text=True)
    cambiadas = 0
    for nombre in lista.stdout.split():
        if nombre in FUERA:
            continue
        ruta = RAIZ / nombre
        antes = ruta.read_text(encoding='utf-8')
        html = fuentes(antes)
        html = propia(html) if nombre in PROPIAS else compartida(html)
        if html != antes:
            ruta.write_text(html, encoding='utf-8')
            cambiadas += 1
    print(f'{cambiadas} páginas actualizadas')


if __name__ == '__main__':
    main()
