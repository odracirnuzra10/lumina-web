#!/usr/bin/env python3
"""Línea negra de Lumina (dic-2026): pasa la paleta «Paños» a blanco, negro piano y negro mate.

Solo cambia colores dentro de <style> y de los .css. No toca textos, títulos, JSON-LD,
enlaces, eventos ni scripts. Es idempotente.
    python3 scripts/linea_negra.py planes.html [otra.html ...]
La portada (css/inicio.css), css/panos.css y /evaluacion se ajustaron a mano.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
HEX = {
    # negros: piano (fondos y botones) y mate (detalle sobre el piano)
    '2A3A63': '0A0A0B', '1B2235': '0C0C0D', '22305A': '1A1A1C', '33446F': '212123', 'A3202F': '0A0A0B', '7F1522': '3A3A3D',
    # rosas y verdes: pasan a grises neutros
    'E9BFB2': 'DCDCDF', 'F1DAD3': 'ECECEE', 'A85B4D': '55555A', '8A4336': '0C0C0D',
    'F3F5F9': 'F5F5F6', 'F1F4F6': 'F3F3F4', '434A5C': '3E3E41', 'DCE6E0': '0A0A0B', 'DDD8D4': 'DCDCDF',
    # intensidad del plan: de claro a negro, en vez de verde, amarillo y rojo
    '2D6A42': '3E3E41', 'E5F1E8': 'FFFFFF', '8C6708': '0C0C0D', 'FBF1D6': 'D9D9DC', '8E2E24': 'FFFFFF', 'FBE9E5': '0C0C0D',
    'A6E0BA': 'E4E4E6', 'F5D575': 'FFFFFF', 'E89890': '0C0C0D',
    # verdes y azulados sueltos de resultados, franquicia y /clinica
    '8FAE9F': 'A9A9AE', '3F6353': '3E3E41', 'EEF3F0': 'F3F3F4', 'F4F6F8': 'F5F5F6', '36474A': '3E3E41', '566074': '55555A',
    # aviso de políticas
    'FFF4DC': 'F3F3F4', 'E8B44C': 'C9C9CD', 'C98A00': '0C0C0D', '3B2A00': '1D1D1F', '7A4E00': '0C0C0D',
}
RGBA = {
    '27,34,53': '12,12,13', '233,191,178': '255,255,255', '236,240,247': '255,255,255',
    '59,122,79': '12,12,13', '181,135,14': '12,12,13', '178,58,46': '12,12,13', '166,224,186': '255,255,255',
    '245,213,117': '255,255,255', '232,152,144': '255,255,255',
}


def colores(css):
    css = re.sub(r'#([0-9A-Fa-f]{6})\b', lambda m: '#' + HEX.get(m[1].upper(), m[1]), css)
    for a, b in RGBA.items():
        css = re.sub(r'rgba\(\s*' + r'\s*,\s*'.join(a.split(',')) + r'\s*,', f'rgba({b},', css)
    return css


def pagina(ruta):
    html = ruta.read_text(encoding='utf-8')
    nuevo = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m[1] + colores(m[2]) + m[3], html, flags=re.S)
    nuevo = nuevo.replace('/img/panos/logo.webp', '/img/panos/logo-negro.webp')
    if nuevo != html:
        ruta.write_text(nuevo, encoding='utf-8')


if __name__ == '__main__':
    for r in sys.argv[1:]:
        pagina(RAIZ / r)
