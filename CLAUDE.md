# Protocolo Lumina — onboarding IA

Repo `lumina-web`. Sitio estático de [protocololumina.cl](https://www.protocololumina.cl). Una tarea = una rama = un PR a `main`. Plan: [`docs/ROADMAP_IA_2026-09.md`](docs/ROADMAP_IA_2026-09.md). Precios: [`docs/H7-PRECIOS.md`](docs/H7-PRECIOS.md).

## Stack

- HTML / CSS / JS estático **en la raíz** (no hay `public/`).
- Vercel: `cleanUrls`, `trailingSlash: false` (`vercel.json`).
- GTM `GTM-TZC56NQ5`. WhatsApp `+56963222683` (`56963222683`). Únicos en la red OACG.
- **23 páginas AEO** generadas desde `scripts/aeo_pages_1.py` … `scripts/aeo_pages_6.py` (+ `aeo_template.py`, `aeo_depth.py`, `aeo_content.py`, `aeo_es.py`).
- **Hand-pages** (no las toca el generador): `index.html`, `planes.html`, `tratamientos/index.html`, `resultados.html`, `evaluacion/index.html`, `franquicia/index.html`, `fundador/index.html`, `capacitacion/index.html`, las 3 `/clinica/*`, `404.html`.
- Fechas JSON-LD: `scripts/schema_dates.py` (`format_schema_date`, zona `America/Santiago`). No inventar el día.

## /evaluacion: breve, sin scroll

El wizard de `/evaluacion` existe para que la paciente deje sus datos sin hacer scroll. **Nunca extiendas el largo vertical de la página ni de sus pasos.** Vale para cualquier cambio de UX/UI, SEO o AEO.

- Nada de bloques nuevos dentro, entre o debajo de los pasos: FAQ, testimonios, texto SEO/AEO, banners, carruseles ni secciones de confianza.
- El contenido nuevo va en otra página (`/preguntas-frecuentes` vía `scripts/aeo_pages_6.py`, `/clinica/*`, fichas de sede) y se enlaza desde allá, no desde el wizard.
- `/evaluacion` no lleva `FAQPage`. Las preguntas de agendamiento viven en `/preguntas-frecuentes`.
- Un paso o un campo nuevo en el formulario necesita aprobación explícita de Ricardo.
- Antes de abrir un PR que toque `/evaluacion`, compara en 375x667 contra `main`: ningún paso puede quedar más alto.

## Commits

Español, **imperativo** (`Corrige…`, `Agrega…`, `Quita…`). No mezclar inglés.

## Verify

```bash
# Sitemap (2026-12-04 = 35, con /politicas-comerciales). No bajar.
grep -c '<loc>' sitemap.xml

# JSON-LD parseable (main 2026-09-13 = 68 bloques, 0 fallos)
python3 - <<'PY'
from pathlib import Path
import json, re
ok = fail = 0
for p in sorted(Path('.').rglob('*.html')):
    if '.git' in p.parts:
        continue
    text = p.read_text(encoding='utf-8', errors='replace')
    for i, b in enumerate(re.findall(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        text, flags=re.I | re.S), 1):
        try:
            json.loads(b); ok += 1
        except Exception as e:
            fail += 1
            print(f'FAIL {p} block{i}: {e}')
print(f'blocks_ok={ok} blocks_fail={fail}')
PY
```

Prohibido en copy (tras L1.1; hoy puede haber hits en `main`):

```bash
grep -nE 'honestás|mismás|direcciónes|evaluaciónes' --include='*.html' --include='*.py' . || true
```

Nunca `AggregateRating` suelto ni `Review` oculto. Español de Chile, sin voseo (`Firmas`, no `Firmás`). Un nodo por `@id` por página.

## Flujo del generador AEO

1. Editar `scripts/aeo_pages_*.py` (nunca el HTML de las 23 a mano).
2. Regenerar sitemap: `python3 scripts/build_aeo.py` (`--date YYYY-MM-DD` o hoy Santiago).
3. Polish HTML: `python3 scripts/aeo_es.py` (solo `AEO_DIRS` + `404.html`; **no** toca `scripts/*.py`).
4. Sobrescribir las 23 HTML desde plantilla: `python3 scripts/build_aeo.py --rebuild-html`. **No** lo uses si las fuentes aún no reproducen el HTML publicado (puente Clinera, leftovers).

`STATIC` + `PUENTE` = 34 `<loc>` (core + 23 AEO + 3 `/clinica/*` + `/fundador` sin slash). `DATE_MOD` sale de `--date` o hoy (`schema_dates.format_schema_date`). `sitemap-images.xml` anida varios `image:image` en un `<url>` por `loc`.

## Políticas Comerciales (2026-12-04)

`/politicas-comerciales` (texto literal en `docs/politicas-comerciales.md`), los enlaces del menú y del pie y el aviso junto a cada precio de `planes.html` los pone `scripts/politicas_comerciales.py` (idempotente). **Después de `build_aeo.py --rebuild-html`, o al agregar una página o un precio, vuelve a correrlo**: el generador AEO no conoce esos enlaces. La fecha se cambia en `VIGENCIA`. La casilla obligatoria del pago está en `evaluacion/index.html` (`pagoAceptaPoliticas`).

## YMYL / schema (resumen)

- Cifra locked (R3): *más de 5.000 pacientes* · *5/5 estrellas en Google*. Un par. No pasar estrellas a schema.
- Persona nombrada en página (R6): solo **Ricardo Alfredo Oyarzún Acuña**. El resto: “profesionales altamente capacitados”. Sin registros Superintendencia inventados. `/equipo` es plantilla honesta; no añadir clínicos ficticios.
- R8 Concepción es **solo Hebe**. Cero trabajo Lumina de Concepción.
- Canonical self **sin** slash, alineado al 308 de Vercel. Excepción actual: `/fundador` (L1.2).
