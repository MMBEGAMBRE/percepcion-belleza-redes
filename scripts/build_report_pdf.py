"""Exporta reports/analytical_report.md a PDF.

Pasos: Markdown -> HTML (librería `markdown`) -> PDF (Microsoft Edge o Google Chrome en modo headless).
Uso, desde la raíz del proyecto:

    python scripts/build_report_pdf.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
ORIGEN = ROOT / "reports" / "analytical_report.md"
HTML = ROOT / "reports" / "analytical_report.html"
PDF = ROOT / "reports" / "analytical_report.pdf"

NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "msedge", "google-chrome", "chromium", "chrome",
]

ESTILO = """
@page { size: Letter; margin: 2.2cm 2.2cm 2.2cm 2.2cm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #191919; }
h1 { font-size: 22pt; margin: 0 0 6pt; }
h2 { font-size: 14pt; border-bottom: 1px solid #e7e7e7; padding-bottom: 3pt; margin-top: 18pt; }
h3 { font-size: 12pt; margin-top: 14pt; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9pt; page-break-inside: avoid; }
th, td { border: 1px solid #d0d0d0; padding: 4pt 6pt; vertical-align: top; text-align: left; }
th { background: #f3f6fa; }
img { max-width: 100%; display: block; margin: 8pt auto 2pt; page-break-inside: avoid; }
p em:only-child { display: block; font-size: 9pt; color: #555; text-align: center; margin-bottom: 10pt; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f5f5f5; padding: 0 2pt; }
blockquote { border-left: 3px solid #257de0; margin-left: 0; padding-left: 10pt; color: #333; }
.portada { text-align: center; padding-top: 5cm; }
.portada h2 { border: none; font-weight: normal; color: #444; }
.salto { page-break-after: always; }
"""


def adaptar_markdown(texto):
    """Adapta el Markdown de GitHub a la librería `markdown`.

    - deja una línea en blanco antes de cada lista;
    - duplica la sangría de las sublistas y de sus párrafos (2 → 4 espacios);
    - permite Markdown dentro de los <div>.
    """
    lista = re.compile(r"^( *)([-*]|\d+\.) ")
    salida = []
    for linea in texto.splitlines():
        es_item = lista.match(linea)
        sangria = len(linea) - len(linea.lstrip(" "))
        if linea.strip() and sangria and not linea.lstrip().startswith("|"):
            linea = " " * (sangria * 2) + linea.lstrip(" ")
        anterior = salida[-1] if salida else ""
        if es_item and anterior.strip() and not lista.match(anterior) and not anterior.startswith(" "):
            salida.append("")
        salida.append(linea)
    return "\n".join(salida).replace("<div class=\"portada\">", "<div class=\"portada\" markdown=\"1\">")


def buscar_navegador():
    for candidato in NAVEGADORES:
        ruta = Path(candidato)
        if ruta.is_file():
            return str(ruta)
        encontrado = shutil.which(candidato)
        if encontrado:
            return encontrado
    sys.exit("No se encontró Edge ni Chrome para generar el PDF.")


def main():
    texto = ORIGEN.read_text(encoding="utf-8")
    cuerpo = markdown.markdown(adaptar_markdown(texto), extensions=["tables", "md_in_html"])
    HTML.write_text(
        f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
        f"<title>Informe analítico</title><style>{ESTILO}</style></head><body>{cuerpo}</body></html>",
        encoding="utf-8",
    )
    subprocess.run(
        [buscar_navegador(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={PDF}", HTML.as_uri()],
        check=True, capture_output=True, timeout=120,
    )
    HTML.unlink()  # el HTML es solo un paso intermedio
    print(f"PDF generado: {PDF.relative_to(ROOT)} ({PDF.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
