#!/usr/bin/env python3
"""Build all AEO HTML pages and sitemap."""
from __future__ import annotations

import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import aeo_template
from aeo_template import ORIGIN, write_page
from schema_dates import date_only, format_schema_date, today_santiago


def all_pages():
    from aeo_pages_1 import PAGES as p1
    from aeo_pages_2 import PAGES as p2
    from aeo_pages_3 import PAGES as p3
    from aeo_pages_4 import PAGES as p4
    from aeo_pages_5 import PAGES as p5
    from aeo_pages_6 import PAGES as p6
    return p1 + p2 + p3 + p4 + p5 + p6


STATIC = [
    ("/", "1.0", "weekly"),
    ("/planes", "0.9", "weekly"),
    ("/tratamientos", "0.88", "weekly"),
    ("/resultados", "0.85", "weekly"),
    ("/evaluacion", "0.8", "weekly"),
    ("/llms.txt", "0.5", "weekly"),
    ("/llms-full.txt", "0.5", "weekly"),
]

# Path canónico sin slash (308 live /fundador/ → /fundador). Prioridad 0.6 / monthly.
PUENTE = [
    ("/clinica/como-confirmamos-tu-hora-por-whatsapp", "0.6", "monthly"),
    ("/clinica/que-pasa-con-tu-ficha-entre-sesiones", "0.6", "monthly"),
    ("/clinica/por-que-respondemos-en-minutos", "0.6", "monthly"),
    ("/fundador", "0.6", "monthly"),
    ("/politicas-comerciales", "0.4", "yearly"),
    ("/politica-de-privacidad", "0.3", "yearly"),
]


def set_date_mod(day: str) -> None:
    aeo_template.DATE_MOD = format_schema_date(day)


def lastmod() -> str:
    return date_only(aeo_template.DATE_MOD)


def current_lastmods() -> dict[str, str]:
    """`loc` → `lastmod` del sitemap publicado (para no pisar fechas de páginas no tocadas)."""
    path = Path(__file__).resolve().parents[1] / "sitemap.xml"
    if not path.exists():
        return {}
    xml = path.read_text(encoding="utf-8")
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", xml))


def sitemap(pages, touched: set[str] | None = None):
    """Sin `touched`: todas las URL con la fecha de hoy. Con `touched`: solo esas cambian de fecha."""
    keep = current_lastmods() if touched is not None else {}
    urls = []
    for loc, pri, freq in STATIC:
        urls.append((ORIGIN + loc, pri, freq))
    for p in pages:
        urls.append((ORIGIN + p["path"], "0.8", "monthly"))
    for loc, pri, freq in PUENTE:
        urls.append((ORIGIN + loc, pri, freq))
    seen = set()
    items = []
    day = lastmod()
    for loc, pri, freq in urls:
        if loc in seen:
            continue
        seen.add(loc)
        when = day
        if touched is not None and loc not in touched and loc in keep:
            when = keep[loc]
        items.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{when}</lastmod>\n"
            f"    <changefreq>{freq}</changefreq>\n    <priority>{pri}</priority>\n  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(items)
        + "\n</urlset>\n"
    )
    Path(__file__).resolve().parents[1].joinpath("sitemap.xml").write_text(xml, encoding="utf-8")
    print("sitemap urls", len(items))


def image_sitemap():
    images = [
        ("/", "/img/hero-endojiwoo.webp", "Lurayen Benavides — caso real EndoJiwoo, Protocolo Lumina"),
        ("/", "/img/panos/rostro.webp", "Zonas del rostro que se evalúan en Lumina: ojeras, manchas, textura, flacidez y papada"),
        ("/", "/img/panos/c21-despues.webp", "Después del lifting facial de tercio medio e inferior, mujer de más de 50 años"),
        ("/", "/img/panos/c20-despues.webp", "Después del lifting facial de tercio medio e inferior, mujer de 35 años"),
        ("/", "/img/panos/c18-despues.webp", "Después del endolaser facial, firmeza y contorno"),
        ("/", "/img/panos/castro.webp", "Dr. Eugenio Castro, médico estético de Protocolo Lumina"),
        ("/resultados", "/img/ana-antes.webp", "Ana Maria Rosales, 57 anos, antes del protocolo de lifting facial"),
        ("/resultados", "/img/ana-despues.webp", "Ana Maria Rosales, 57 anos, despues del protocolo de lifting facial"),
        ("/resultados", "/img/11.webp", "Antes y despues luminosidad, plan Eternal Gangnam"),
        ("/resultados", "/img/13.webp", "Antes y despues firmeza ovalo facial, Eternal Gangnam"),
        ("/resultados", "/img/15.webp", "Antes y despues textura e hidratacion, Armonia de Busan"),
        ("/resultados", "/img/19.webp", "Lifting facial masculino tercio medio e inferior, Eternal Gangnam"),
        ("/resultados", "/img/20.webp", "Lifting facial mujer 35 anos, Eternal Gangnam"),
        ("/resultados", "/img/21.webp", "Lifting tercio medio e inferior mujer 50+, Armonia de Busan"),
    ]
    by_loc: OrderedDict[str, list[tuple[str, str]]] = OrderedDict()
    for page, img, cap in images:
        by_loc.setdefault(ORIGIN + page, []).append((ORIGIN + img, cap))
    blocks = []
    for loc, imgs in by_loc.items():
        inner = "\n".join(
            "    <image:image>\n"
            f"      <image:loc>{img}</image:loc>\n"
            f"      <image:caption>{cap}</image:caption>\n"
            f"      <image:title>{cap}</image:title>\n"
            "    </image:image>"
            for img, cap in imgs
        )
        blocks.append(f"  <url>\n    <loc>{loc}</loc>\n{inner}\n  </url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(blocks)
        + "\n</urlset>\n"
    )
    Path(__file__).resolve().parents[1].joinpath("sitemap-images.xml").write_text(xml, encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Regenera sitemap AEO. HTML solo con --rebuild-html.")
    parser.add_argument(
        "--date",
        default=None,
        help="YYYY-MM-DD para DATE_MOD (America/Santiago). Default: hoy.",
    )
    parser.add_argument(
        "--rebuild-html",
        action="store_true",
        help="Sobrescribe las 23 páginas AEO. Por defecto se conservan.",
    )
    parser.add_argument(
        "--only",
        action="append",
        default=None,
        metavar="PATH",
        help=(
            "Reescribe solo esta página AEO (repetible, p. ej. --only /hifu-facial). "
            "En el sitemap solo cambia el lastmod de esas URL."
        ),
    )
    args = parser.parse_args(argv)
    day = args.date or today_santiago().isoformat()
    set_date_mod(day)
    aeo_template.REBUILD_HTML = bool(args.rebuild_html)

    pages = all_pages()
    only = None
    if args.only:
        only = {"/" + o.strip("/") for o in args.only}
        unknown = only - {p["path"] for p in pages}
        if unknown:
            raise SystemExit(f"No son páginas AEO: {sorted(unknown)}")
        aeo_template.REBUILD_HTML = True
    from aeo_depth import DEPTH

    for p in pages:
        if only is not None and p["path"] not in only:
            continue
        extra = DEPTH.get(p["path"])
        if extra:
            p = dict(p)
            p["body"] = p.get("body", "") + "\n" + "\n".join(extra)
        write_page(p)
    sitemap(pages, touched={ORIGIN + o for o in only} if only is not None else None)
    image_sitemap()
    print("pages", len(pages), "date", day, "rebuild_html", aeo_template.REBUILD_HTML, "only", sorted(only or []))


if __name__ == "__main__":
    main()
