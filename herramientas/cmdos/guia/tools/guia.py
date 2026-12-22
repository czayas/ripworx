#!/usr/bin/env python3
"""
(Copia de tools/guia.py de czayas/rush, commit 58796bd, para la guía de CMD-OS: el único cambio es
que la portadilla nombra el producto de la guía, t['producto'], en lugar de "RUSH 64", y que la
página de la edición se saltea el homenaje si viene vacío.)

guia.py — arma la Guía del usuario de RUSH 64 en PDF (homenaje a la "Commodore 64 User's Guide"):

    python3 tools/guia.py [IDIOMAS...]        (de entrada: es en)

Salida en build/guia:
  rush64-user-guide-es-VERSION.pdf / rush64-user-guide-en-VERSION.pdf    la guía completa, con la
      tapa y la contratapa; el mismo nombre en los dos idiomas, y VERSION es la de RUSH que
      documenta (pedidos de Carlos, 30/11/2026)

Fuentes: docs/guia/guia-<idioma>.md (el texto), docs/guia/contratapa-<idioma>.md,
docs/guia/estilo.css, docs/guia/fuentes, docs/guia/img. Los dibujos de la tapa los hace
tools/guia_tapa.py (este programa lo llama).

Necesita pandoc, Python 3 con weasyprint, beautifulsoup4, numpy y pillow. En Manjaro:
    sudo pacman -S --needed pandoc python-weasyprint python-beautifulsoup4 python-numpy python-pillow python-pypdf ttf-dejavu

Convenciones del texto (Markdown de pandoc):
  # Título            capítulo (con su página de apertura: CAPÍTULO n, el título y sus temas)
  # Título {.intro}   la introducción (en las primeras páginas, numeradas i, ii, iii...)
  # Título {.apendices}  la apertura de los apéndices; cada apéndice es un ## dentro
  # Título {ilus="img/x.png"}  un capítulo con una ilustración en su apertura
  ## / ###            secciones y subsecciones (las ## van al índice general)
  {CTRL}              una tecla (recuadro negro), fuera del código
  ![pie](img/x.png){.pantalla globo="texto"}   captura de pantalla, con un globo opcional
  ::: nota            una nota (NOTA: / NOTE:)
  @VERSION@           la versión de RUSH (del archivo VERSION)
"""
import datetime
import html
import os
import re
import subprocess
import sys

from bs4 import BeautifulSoup, NavigableString
import weasyprint

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIA = os.path.join(RAIZ, 'docs', 'guia')
SALIDA = os.path.join(RAIZ, 'build', 'guia')
# la versión de RUSH que documenta la guía: la del archivo VERSION, salvo que se diga otra con la
# variable GUIA_VERSION (cuando main ya tiene una versión nueva y la guía todavía no se puso al día)
VERSION = os.environ.get('GUIA_VERSION') or open(os.path.join(RAIZ, 'VERSION')).read().strip()

TEXTOS = {
    'es': dict(capitulo='Capítulo', apendices='Apéndices', indice='Índice general',
               titulo='Guía del usuario', subtitulo='Para la Commodore 64', portadilla='Guía del usuario',
               archivo='rush64-user-guide-es-{v}.pdf',
               sub='Retro Informática Paraguay', version='Versión',
               edicion=['Primera edición – 2026', 'Para RUSH 64 versión {v}', 'Esta revisión: {r}'],
               homenaje='Con diseño en homenaje a la <i>Commodore 64 User’s Guide</i>, '
                        'publicada por Commodore Business Machines en 1982.',
               legal=['RUSH 64 © 2026 RIPworx. Licencia Creative Commons BY-NC-ND 4.0: puedes '
                      'compartir esta guía tal cual, sin fines comerciales y nombrando a los autores.',
                      'Commodore 64, Commodore 128, 1541, 1571 y 1581 son marcas de sus respectivos '
                      'dueños. RUSH no está asociado a ellos.',
                      'Las especificaciones pueden cambiar.']),
    'en': dict(capitulo='Chapter', apendices='Appendices', indice='Table of contents',
               titulo='User’s Guide', subtitulo='For the Commodore 64', portadilla='User’s Guide',
               archivo='rush64-user-guide-en-{v}.pdf',
               sub='Retro Informática Paraguay', version='Version',
               edicion=['First edition – 2026', 'For RUSH 64 version {v}', 'This revision: {r}'],
               homenaje='Designed as a tribute to the <i>Commodore 64 User’s Guide</i>, '
                        'published by Commodore Business Machines in 1982.',
               legal=['RUSH 64 © 2026 RIPworx. Licensed under Creative Commons BY-NC-ND 4.0: you may '
                      'share this guide as is, non-commercially, crediting the authors.',
                      'Commodore 64, Commodore 128, 1541, 1571 and 1581 are trademarks of their '
                      'respective owners. RUSH is not affiliated with them.',
                      'Specifications subject to change.']),
}


def pandoc(texto):
    r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html5', '--wrap=none'],
                       input=texto, capture_output=True, text=True, check=True)
    return r.stdout


def teclas(soup):
    """{CTRL} → <kbd>CTRL</kbd>, salvo dentro del código"""
    for nodo in list(soup.find_all(string=re.compile(r'\{[A-Z0-9=/ ←→↑↓+*:?!%^$£@-]+\}'))):
        if nodo.find_parent(['code', 'pre']):
            continue
        partes = re.split(r'\{([A-Z0-9=/ ←→↑↓+*:?!%^$£@-]+)\}', str(nodo))
        nuevos = []
        for i, p in enumerate(partes):
            if i % 2:
                k = soup.new_tag('kbd')
                k.string = p
                nuevos.append(k)
            elif p:
                nuevos.append(NavigableString(p))
        for n in nuevos:
            nodo.insert_before(n)
        nodo.extract()


def pantallas(soup):
    """las imágenes con clase pantalla → <figure class="pantalla"> con el globo"""
    for img in soup.find_all('img', class_='pantalla'):
        fig = img.find_parent('figure')
        if fig is None:
            fig = soup.new_tag('figure')
            img.wrap(fig)
            if fig.parent.name == 'p' and len(fig.parent.contents) == 1:
                fig.parent.unwrap()
        fig['class'] = ['pantalla']
        globo = img.get('data-globo') or img.get('globo')
        if globo:
            g = soup.new_tag('div', attrs={'class': 'globo'})
            g.string = globo
            # opcional: dónde va el globo (globo-x, globo-y: % de la figura) y la colita hacia abajo
            # (globo-cola="abajo", globo-cola-x: % del globo). Sin ellos, como siempre.
            def at(n):
                return img.get('data-' + n) or img.get(n)
            estilo = ''.join(f'{k}: {at(a)}; ' for a, k in (('globo-x', 'left'), ('globo-y', 'top'))
                             if at(a))
            if at('globo-cola') == 'abajo':
                g['class'] = ['globo', 'abajo']
            if at('globo-cola-x'):
                g['data-cola'] = at('globo-cola-x')
                estilo += f'--cola: {at("globo-cola-x")}; '
            if estilo:
                g['style'] = estilo.strip()
            fig.append(g)


TIPOS = {'interno': 'interno', 'internal': 'interno', 'externo': 'externo',
         'external': 'externo', 'alias': 'alias'}


def barras(soup):
    """en las tablas, `a \\| b` deja la barra invertida dentro del código: se quita"""
    for c in soup.select('td code'):
        if '\\|' in c.get_text():
            c.string = c.get_text().replace('\\|', '|')


def tipos(soup):
    """apéndice B: un ícono delante del tipo de cada comando (chip, disquete, eslabón)"""
    def icono(t):
        return soup.new_tag('img', attrs={'class': 'tipo', 'src': f'img/tipo-{t}.svg', 'alt': ''})
    for tabla in soup.find_all('table'):
        cab = [th.get_text().strip().lower() for th in tabla.find_all('th')]
        if not cab or cab[-1] not in ('tipo', 'type'):
            continue
        tabla['class'] = 'comandos'               # anchos fijos de las columnas (estilo.css)
        for cg in tabla.find_all('colgroup'):
            cg.decompose()
        for fila in tabla.find_all('tr'):
            celdas = fila.find_all('td')
            if celdas and celdas[-1].get_text().strip() in TIPOS:
                celdas[-1].insert(0, icono(TIPOS[celdas[-1].get_text().strip()]))
                celdas[-1]['class'] = 'tipo'
    for sp in soup.find_all('span', class_='tipo'):       # la leyenda: <span class="tipo">interno</span>
        sp.insert(0, icono(TIPOS[sp.get_text().strip()]))


def armar_cuerpo(soup, t):
    """reparte el texto en introducción, capítulos y apéndices; devuelve (intro, cuerpo, índice)"""
    intro, cuerpo, indice = [], [], []
    actual, cap = None, 0
    for el in list(soup.children):
        if isinstance(el, NavigableString):
            continue
        if el.name == 'h1':
            clases = el.get('class', [])
            sec = soup.new_tag('section')
            if 'intro' in clases:
                sec['class'] = ['introduccion', 'frontal']
                h = soup.new_tag('h2', id=el.get('id'))
                h.string = el.get_text()
                sec.append(h)
                intro.append(sec)
                indice.append((1, el.get_text(), el.get('id'), 'frontal'))
            else:
                sec['class'] = ['capitulo']
                ap = soup.new_tag('div', attrs={'class': 'apertura'})
                p = soup.new_tag('p', attrs={'class': 'cap'})
                if 'apendices' in clases:
                    p.string = t['apendices']
                    titulo = el.get_text()
                    etiqueta = el.get_text()
                else:
                    cap += 1
                    p.append(t['capitulo'])
                    n = soup.new_tag('span', attrs={'class': 'num'})
                    n.string = str(cap)
                    p.append(n)
                    titulo = el.get_text()
                    etiqueta = f'{cap}. {titulo}'
                ap.append(p)
                h1 = soup.new_tag('h1', id=el.get('id'))
                h1.string = titulo if 'apendices' not in clases else ''
                ap.append(h1)
                ap.append(soup.new_tag('ul'))
                # una ilustración en la apertura (# Título {ilus="img/x.png"}), si la tiene
                ilus = el.get('data-ilus') or el.get('ilus')
                if ilus:
                    ap.append(soup.new_tag('img', attrs={'class': 'ilus', 'src': ilus, 'alt': ''}))
                sec.append(ap)
                cuerpo.append(sec)
                indice.append((1, etiqueta, el.get('id'), 'cuerpo'))
            actual = sec
            el.extract()
            continue
        if actual is None:
            continue
        if el.name == 'h2':
            if 'capitulo' in actual['class']:
                li = soup.new_tag('li')
                li.string = el.get_text()
                actual.find('ul').append(li)
            indice.append((2, el.get_text(), el.get('id'),
                           'frontal' if 'frontal' in actual['class'] else 'cuerpo'))
        actual.append(el.extract())
    return intro, cuerpo, indice


def pagina(cuerpo_html, lang, extra_css='', css='estilo.css'):
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{css}"><style>{extra_css}</style></head>'
            f'<body>{cuerpo_html}</body></html>')


def render(texto_html, base=None):
    return weasyprint.HTML(string=texto_html, base_url=(base or GUIA) + '/').render()


def posiciones(doc):
    """{id: (página desde 0, y en px desde arriba)} de un documento ya armado"""
    pos = {}
    for i, p in enumerate(doc.pages):
        for a, xy in p.anchors.items():
            pos.setdefault(a, (i, xy[1]))
    return pos


def vinculos(salida, docs, alto_pt):
    """los vínculos internos entre documentos distintos (el índice general → el cuerpo): WeasyPrint
    no los resuelve, así que se agregan al PDF final con pypdf"""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject, NameObject,
                               NumberObject)
    pos, enlaces, base = {}, [], 0
    for doc, inicio in docs:
        for ident, (pg, y) in posiciones(doc).items():
            pos.setdefault(ident, (inicio + pg, y))
        for i, p in enumerate(doc.pages):
            mayor = {}                        # un rectángulo por destino: el más grande (el <a>)
            for tipo, destino, (x0, y0, x1, y1), *_ in p.links:
                if tipo == 'internal':
                    r0 = mayor.get(destino)
                    if r0 is None or (x1 - x0) * (y1 - y0) > (r0[2] - r0[0]) * (r0[3] - r0[1]):
                        mayor[destino] = (x0, y0, x1, y1)
            enlaces += [(inicio + i, d, r) for d, r in mayor.items()]
    r = PdfReader(salida)
    w = PdfWriter(clone_from=r)
    k = 0.75                                  # px CSS → puntos
    for pagina in w.pages:                    # se sacan los vínculos que puso WeasyPrint
        if '/Annots' in pagina:
            quedan = [a for a in pagina['/Annots'] if a.get_object().get('/Subtype') != '/Link'
                      or '/A' in a.get_object() and a.get_object()['/A'].get('/S') == '/URI']
            pagina[NameObject('/Annots')] = ArrayObject(quedan)
    for pg, destino, (x0, y0, x1, y1) in enlaces:
        if destino not in pos:
            continue
        dpg, dy = pos[destino]
        anot = DictionaryObject({
            NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'),
            NameObject('/Rect'): ArrayObject([FloatObject(x0 * k), FloatObject(alto_pt - y1 * k),
                                              FloatObject(x1 * k), FloatObject(alto_pt - y0 * k)]),
            NameObject('/Border'): ArrayObject([NumberObject(0)] * 3),
            NameObject('/Dest'): ArrayObject([w.pages[dpg].indirect_reference, NameObject('/XYZ'),
                                              FloatObject(0), FloatObject(alto_pt - dy * k + 12),
                                              FloatObject(0)]),
        })
        pagina = w.pages[pg]
        if '/Annots' not in pagina:
            pagina[NameObject('/Annots')] = ArrayObject()
        pagina['/Annots'].append(w._add_object(anot))
    w.write(salida)


def paginas_de(doc):
    """{id: número de página (desde 1)} de un documento ya armado"""
    pags = {}
    for i, p in enumerate(doc.pages):
        for a in p.anchors:
            pags.setdefault(a, i + 1)
    return pags


def roman(n):
    out = ''
    for v, s in ((10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')):
        while n >= v:
            out += s
            n -= v
    return out


def tapa_html(lang, t, rev):
    b = SALIDA.replace('\\', '/')
    frente = (f'<section class="tapa"><img class="fondo" src="file://{b}/frente-{lang}.svg">'
              f'<img class="logo" src="file://{b}/logo.svg">'
              f'<div class="titulo">{t["titulo"]}</div><div class="subtitulo">{t["subtitulo"]}</div>'
              f'<img class="monitor" src="file://{b}/pantalla-{lang}.png">'
              f'<div class="version">{t["version"]} {VERSION}</div>'
              f'<div class="marca"><img src="file://{b}/ripworx.png"><div class="sub">{t["sub"]}</div></div>'
              '</section>')
    contra_md = open(os.path.join(GUIA, f'contratapa-{lang}.md')).read()
    dorso = (f'<section class="tapa contratapa"><img class="fondo" src="file://{b}/dorso-{lang}.svg">'
             f'<div class="texto">{pandoc(contra_md)}</div>'
             f'<div class="pie"><img src="file://{b}/ripworx.png"><div class="web">ripworx.dev</div>'
             f'<div class="rev">RUSH 64 {VERSION} · {rev}</div></div></section>')
    return frente, dorso


def armar(lang, g=None):
    """arma un PDF. g = otra guía de la misma familia (tools/guias.py): un diccionario con
    'textos' (como TEXTOS[lang]), 'md' (el texto), 'base' (la carpeta de sus imágenes), 'css' (la
    ruta de estilo.css), 'extra_css', 'tapa' (función rev → (frente, dorso)) y 'salida' (la carpeta).
    Sin g, la Guía del usuario."""
    g = g or {}
    t = g.get('textos') or TEXTOS[lang]
    base, css, extra = g.get('base'), g.get('css', 'estilo.css'), g.get('extra_css', '')

    def render(texto_html):
        return globals()['render'](texto_html, base)

    def pagina(cuerpo_html, lang):
        return globals()['pagina'](cuerpo_html, lang, extra, css)
    hoy = datetime.date.today()
    rev = f'R{hoy:%y%m%d}-01'
    md = open(g.get('md') or os.path.join(GUIA, f'guia-{lang}.md')).read().replace('@VERSION@', VERSION)
    soup = BeautifulSoup(pandoc(md), 'html.parser')
    teclas(soup)
    pantallas(soup)
    tipos(soup)
    barras(soup)
    intro, cuerpo, indice = armar_cuerpo(soup, t)
    frente, dorso = g['tapa'](rev) if 'tapa' in g else tapa_html(lang, t, rev)

    # 1) el cuerpo (capítulos y apéndices), numerado desde 1; par, para que la contratapa quede atrás
    doc_cuerpo = render(pagina(''.join(str(s) for s in cuerpo), lang))
    pags = paginas_de(doc_cuerpo)

    # 2) las primeras páginas: portadilla, edición, índice general (con los números del cuerpo), intro
    portadilla = (f'<div class="portadilla frontal"><div class="t1">{t.get("producto", "RUSH 64")} &nbsp;<br>'
                  f'{t["portadilla"]}</div></div>')
    ed = '<br>'.join(e.format(v=VERSION, r=rev) for e in t['edicion'])
    legal = ''.join(f'<p>{x}</p>' for x in [t['homenaje']] + t['legal'] if x)
    edicion = f'<div class="edicion frontal"><p>{ed}</p><div class="legal">{legal}</div></div>'

    def nav(pags_frontal):
        items = []
        for nivel, texto, ident, donde in indice:
            if donde == 'frontal':
                pg = roman(pags_frontal.get(ident, 0)) if pags_frontal else ''
            else:
                pg = str(pags.get(ident, ''))
            items.append(f'<li class="n{nivel}"><a href="#{ident}"><span class="txt">{html.escape(texto)}</span>'
                         f'<span class="pts"></span><span class="pag">{pg}</span></a></li>')
        return (f'<nav class="indice frontal"><h2>{t["indice"]}</h2><ol>{"".join(items)}</ol></nav>')

    def frontal(pf):
        return pagina(portadilla + edicion + nav(pf) + ''.join(str(s) for s in intro), lang)

    doc_frontal = render(frontal(None))
    doc_frontal = render(frontal(paginas_de(doc_frontal)))
    doc_tapa = render(pagina(frente, lang))
    doc_dorso = render(pagina(dorso, lang))

    # sin páginas en blanco (pedido de Carlos): tapa, primeras páginas, cuerpo y contratapa seguidos
    todas = list(doc_tapa.pages)
    i_frontal = len(todas)
    todas += list(doc_frontal.pages)
    i_cuerpo = len(todas)
    todas += list(doc_cuerpo.pages)
    todas += list(doc_dorso.pages)
    salida = os.path.join(g.get('salida', SALIDA), t['archivo'].format(v=VERSION))
    doc_tapa.copy(todas).write_pdf(salida)
    vinculos(salida, [(doc_frontal, i_frontal), (doc_cuerpo, i_cuerpo)], 235 / 25.4 * 72)
    print(salida, len(todas), 'páginas')
    return salida



def main():
    os.makedirs(SALIDA, exist_ok=True)
    subprocess.run([sys.executable, os.path.join(RAIZ, 'tools', 'guia_tapa.py'), SALIDA],
                   check=True, stdout=subprocess.DEVNULL)
    hay = [l for l in ('es', 'en') if os.path.exists(os.path.join(GUIA, f'guia-{l}.md'))]
    for lang in (sys.argv[1:] or hay):
        armar(lang)


if __name__ == '__main__':
    main()
