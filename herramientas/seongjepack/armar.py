#!/usr/bin/env python3
"""
Arma el manual del Seong Je Pack en PDF (A4), como el de Pothole Rush:
manual/MANUAL.<idioma>.md -> build/SeongJePack-Manual-<IDIOMA>.pdf

Uso: python3 herramientas/seongjepack/armar.py [es] [en]
Necesita python-markdown y WeasyPrint. Las imágenes están en manual/img (capturas.sh las rehace).
"""
import os
import sys

import markdown
from weasyprint import HTML

AQUI = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.join(AQUI, 'manual')
SAL = os.path.join(AQUI, 'build')
TITULO = {'en': 'Instructions', 'es': 'Instrucciones'}


def armar(idioma):
    with open(os.path.join(DOC, f'MANUAL.{idioma}.md'), encoding='utf-8') as f:
        texto = f.read()
    cuerpo = markdown.markdown(texto, extensions=['md_in_html', 'tables', 'attr_list'])
    html = (f'<!doctype html><html lang="{idioma}"><head><meta charset="utf-8">'
            f'<title>Seong Je Pack: {TITULO[idioma]}</title>'
            f'<link rel="stylesheet" href="estilo.css"></head><body>{cuerpo}</body></html>')
    os.makedirs(SAL, exist_ok=True)
    pdf = os.path.join(SAL, f'SeongJePack-Manual-{idioma.upper()}.pdf')
    HTML(string=html, base_url=DOC + '/').write_pdf(pdf)
    print('->', os.path.relpath(pdf, AQUI))


if __name__ == '__main__':
    for i in (sys.argv[1:] or ['es', 'en']):
        armar(i)
