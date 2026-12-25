"""Genera /en/, /pt/, /fr/, /zh/ y /gn/ a partir de index.html y js/i18n.js.

Cuándo hace falta correrlo:
  - Cambiaste la ESTRUCTURA de index.html (una sección, un botón, un precio).
  - Cambiaste textos en js/i18n.js (la página ya los muestra sola, pero así
    también queda actualizado lo que leen WhatsApp, LinkedIn y Google).

Cómo:  python herramientas/generar_idiomas.py
No edites a mano los index.html de esas carpetas: se pisan al generar.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://alexriver0s.github.io/"
LOCALES = {"en": "en_US", "pt": "pt_BR", "fr": "fr_FR", "zh": "zh_CN", "gn": "gn_PY"}
SIN_INDEXAR = {"gn"}  # borrador: sacalo de acá cuando lo revise un hablante nativo


def leer_idiomas():
    js = (RAIZ / "js/i18n.js").read_text(encoding="utf-8")
    js = js[: js.index("\n};")]
    marcas = list(re.finditer(r"\n  ([a-z]{2}): \{", js))
    idiomas = {}
    for i, m in enumerate(marcas):
        fin = marcas[i + 1].start() if i + 1 < len(marcas) else len(js)
        pares = re.findall(r"'([\w.]+)':\s*'((?:[^'\\]|\\.)*)'", js[m.end():fin])
        idiomas[m[1]] = {k: v.replace("\\'", "'") for k, v in pares}
    return idiomas


def atributo(texto):
    return texto.replace("&", "&amp;").replace('"', "&quot;")


def generar(base, codigo, t):
    h = base
    # Bloques que solo existen en español (enlaces a las páginas de servicio)
    h = re.sub(r'\s*<(a|nav)\b[^>]*\bdata-solo-es\b.*?</\1>', "", h, flags=re.S)
    # Textos
    def texto(m):
        return m[1] + t.get(m[3], m[4]) + m[5]
    h = re.sub(r'(<(\w+)\b[^>]*\bdata-i18n(?:-html)?="([^"]+)"[^>]*>)(.*?)(</\2>)', texto, h, flags=re.S)
    h = re.sub(r'(data-i18n-aria="([^"]+)" aria-label=")[^"]*"',
               lambda m: m[1] + atributo(t[m[2]]) + '"', h)
    # Cabecera
    url = f"{URL}{codigo}/"
    titulo, desc = atributo(t["doc.title"]), atributo(t["doc.desc"])
    h = h.replace('<html lang="es" data-raiz="./">', f'<html lang="{codigo}" data-raiz="../">')
    h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{titulo}</title>", h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + desc, h)
    for prop in ("og:title", "twitter:title"):
        h = re.sub(rf'(="{prop}" content=")[^"]*', lambda m: m[1] + titulo, h)
    for prop in ("og:description", "twitter:description"):
        h = re.sub(rf'(="{prop}" content=")[^"]*', lambda m: m[1] + desc, h)
    h = h.replace(f'<link rel="canonical" href="{URL}">', f'<link rel="canonical" href="{url}">')
    h = h.replace(f'<meta property="og:url" content="{URL}">', f'<meta property="og:url" content="{url}">')
    h = re.sub(r'(property="og:locale" content=")[^"]*', lambda m: m[1] + LOCALES[codigo], h)
    h = re.sub(r'\n  <meta property="og:locale:alternate"[^>]*>', "", h)
    # Los datos del negocio se declaran una sola vez, en la portada
    h = re.sub(r'\n  <!-- =+ DATOS ESTRUCTURADOS.*?</script>', "", h, flags=re.S)
    if codigo in SIN_INDEXAR:
        h = re.sub(r'\n  <link rel="alternate"[^>]*>', "", h)
        h = re.sub(r'\n  <!-- =+ VERSIONES POR IDIOMA.*?-->', "", h, flags=re.S)
        h = h.replace("</title>", '</title>\n  <meta name="robots" content="noindex, follow">', 1)
    # Rutas: estas páginas viven una carpeta más adentro
    h = re.sub(r'(href|src)="(css/|js/|favicon|apple-touch|(?:en|pt|fr|zh)/)', r'\1="../\2', h)
    h = h.replace('href="./"', 'href="../"')
    aviso = "<!-- ARCHIVO GENERADO por herramientas/generar_idiomas.py. No editar a mano. -->"
    return h.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n" + aviso, 1)


if __name__ == "__main__":
    idiomas = leer_idiomas()
    base = (RAIZ / "index.html").read_text(encoding="utf-8")
    for codigo in LOCALES:
        destino = RAIZ / codigo / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(generar(base, codigo, idiomas[codigo]), encoding="utf-8", newline="\n")
        print("generado", destino.relative_to(RAIZ))
