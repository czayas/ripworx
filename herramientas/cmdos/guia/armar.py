#!/usr/bin/env python3
"""
Arma la Guía del usuario de CMD-OS (de Oscar Flor) en PDF, de la misma familia que las guías de
RUSH 64: el mismo tamaño, las mismas tipografías y el mismo estilo interior, con su propia tapa.

    python3 herramientas/cmdos/guia/armar.py [es] [en]

Salida: herramientas/cmdos/guia/build/cmdos-user-guide-<idioma>-VERSION.pdf
Fuentes: docs/cmdos/guia-<idioma>.md (el texto), docs/cmdos/contratapa-<idioma>.md,
docs/cmdos/img (las capturas: herramientas/cmdos/capturas.py), docs/guia (la hoja de estilo, las
fuentes y el logo de RIPworx, copiados de czayas/rush). tools/guia.py y tools/guia_tapa.py son
copias de los de RUSH (ver el comienzo de cada uno).

La tapa: el logo de CMD-OS (el de su pantalla de VER, pasado a vectores), las cuatro disqueteras
y la memoria expandida unidas por un caño al monitor, y abajo los comandos de todos los días.
Necesita lo mismo que las guías de RUSH: pandoc, weasyprint, beautifulsoup4, numpy, pillow, pypdf.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ['GUIA_VERSION'] = open(os.path.join(AQUI, 'VERSION')).read().strip()
sys.path.insert(0, os.path.join(AQUI, 'tools'))
sys.argv = sys.argv[:1] + [a for a in sys.argv[1:]]
import guia  # noqa: E402
import guia_tapa as gt  # noqa: E402
from PIL import Image  # noqa: E402

DOCS = os.path.join(AQUI, 'docs', 'cmdos')
SALIDA = os.path.join(AQUI, 'build')
W, H, AO = gt.W, gt.H, gt.AZUL_OSC
CIAN = '#70ffff'                      # el cian de CMD-OS
BARRA = ['#ffffff', '#b8b8b8', '#707070', '#7070ff', '#0000aa', '#ff7070', '#aa0000', '#ffff70']

TEXTOS = {
    'es': dict(guia.TEXTOS['es'], producto='CMD-OS', titulo='Guía del usuario', portadilla='Guía del usuario',
               subtitulo='Para la Commodore 128', archivo='cmdos-user-guide-es-{v}.pdf',
               edicion=['Primera edición – 2026', 'Para CMD-OS versión {v}', 'Esta revisión: {r}'],
               homenaje='Con diseño en homenaje a la <i>Commodore 128 System Guide</i>, publicada por '
                        'Commodore Business Machines en 1985.',
               legal=['CMD-OS © 2026 Oscar Flor («Crazy Retro Boy»), con licencia MIT.',
                      'Esta guía © 2026 RIPworx. Licencia Creative Commons BY-NC-ND 4.0: puedes '
                      'compartirla tal cual, sin fines comerciales y nombrando a los autores.',
                      'Commodore 128, 1541, 1571, 1581 y 1750 son marcas de sus respectivos dueños. '
                      'CMD-OS no está asociado a ellos.']),
    'en': dict(guia.TEXTOS['en'], producto='CMD-OS', titulo='User’s Guide', portadilla='User’s Guide',
               subtitulo='For the Commodore 128', archivo='cmdos-user-guide-en-{v}.pdf',
               edicion=['First edition – 2026', 'For CMD-OS version {v}', 'This revision: {r}'],
               homenaje='Designed as a tribute to the <i>Commodore 128 System Guide</i>, published by '
                        'Commodore Business Machines in 1985.',
               legal=['CMD-OS © 2026 Oscar Flor (“Crazy Retro Boy”), MIT licence.',
                      'This guide © 2026 RIPworx. Licensed under Creative Commons BY-NC-ND 4.0: you '
                      'may share it as is, non-commercially, crediting the authors.',
                      'Commodore 128, 1541, 1571, 1581 and 1750 are trademarks of their respective '
                      'owners. CMD-OS is not affiliated with them.']),
}
CHIPS = ['EDIT', 'BASIC', 'COMPOSE', 'PLAY']
CSS = ('.tapa .chips { position: absolute; top: 59.5mm; left: 0; right: 0; text-align: center; } '
       '.tapa .chips span { display: inline-block; margin: 0 1.2mm; padding: 0.6mm 2mm; '
       'border: 0.8pt solid #9fc0ff; border-radius: 1.2mm; font: 700 8pt JBMono, "DejaVu Sans Mono"; '
       'color: #fff; } '
       'code, pre, kbd { font-variant-ligatures: none; font-feature-settings: "calt" 0, "liga" 0; } '
       # las capturas del VDC son anchas (80 columnas): casi todo el ancho de la caja de texto
       'figure.pantalla { width: 96%; } '
       '.tapa .logo { width: 56mm; }')


def txt(x, y, t, tam=8, col=AO, peso=400, anchor='start'):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return (f'<text x="{x}" y="{y}" font-family="JBMono, DejaVu Sans Mono" font-size="{tam}" '
            f'font-weight="{peso}" fill="{col}" text-anchor="{anchor}" xml:space="preserve">{t}</text>')


def logo_svg():
    """el logo de la pantalla de VER, punto por punto (cada tramo de puntos encendidos, un
    rectángulo), con la barra de colores del arranque debajo"""
    im = Image.open(os.path.join(DOCS, 'img', 'en-ver.png')).convert('RGB').crop((100, 125, 450, 190))
    px = im.load()
    encendido = [[sum(px[x, y]) > 300 for x in range(im.width)] for y in range(im.height)]
    ys = [y for y in range(im.height) if any(encendido[y])]
    xs = [x for x in range(im.width) if any(encendido[y][x] for y in range(im.height))]
    x0, y0 = min(xs), min(ys)
    ancho, alto = max(xs) - x0 + 1, max(ys) - y0 + 1
    alto_total = alto + 10
    # el viewBox en puntos del VDC; el dibujo, el doble de alto (los puntos del VDC son altos)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto_total}" '
         f'width="{ancho * 4}" height="{alto_total * 8}" preserveAspectRatio="none">']
    for y in range(y0, y0 + alto):
        x = x0
        while x < x0 + ancho:
            if encendido[y][x]:
                k = x
                while k < x0 + ancho and encendido[y][k]:
                    k += 1
                s.append(f'<rect x="{x - x0}" y="{y - y0}" width="{k - x}" height="1.02" fill="{CIAN}"/>')
                x = k
            x += 1
    paso = ancho / len(BARRA) * 0.6
    xb = (ancho - paso * len(BARRA)) / 2
    for i, c in enumerate(BARRA):
        s.append(f'<rect x="{xb + i * paso:.2f}" y="{alto + 5}" width="{paso:.2f}" height="4" fill="{c}"/>')
    s.append('</svg>')
    return '\n'.join(s)


def cano(d):
    return [f'<path d="{d}" fill="none" stroke="{AO}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="#c8d6f0" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" '
            'transform="translate(-1.6,-1.6)"/>']


def unidad(x, y, letra, nombre, memoria=False):
    """una disquetera 1571 (o el cartucho de memoria), vista de frente"""
    w, h = 112, 30
    s = [f'<rect x="{x + 3}" y="{y + 4}" width="{w}" height="{h}" rx="3" fill="#050a20" fill-opacity="0.45"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#e9e4d4" stroke="{AO}" stroke-width="2"/>']
    if memoria:
        s += [f'<rect x="{x + 30}" y="{y + 8}" width="{w - 38}" height="{h - 16}" fill="#3a3a44"/>']
        s += [f'<rect x="{x + 34 + i * 9}" y="{y + 11}" width="6" height="{h - 22}" fill="#c9b458"/>' for i in range(8)]
    else:
        s += [f'<rect x="{x + 30}" y="{y + 12}" width="{w - 40}" height="5" rx="1.5" fill="#3a3a44"/>',
              f'<rect x="{x + 56}" y="{y + 9}" width="12" height="3" fill="#3a3a44"/>',
              f'<circle cx="{x + w - 9}" cy="{y + h - 7}" r="2.2" fill="#d50000"/>']
    s += [f'<rect x="{x}" y="{y}" width="24" height="{h}" rx="3" fill="{AO}"/>',
          txt(x + 12, y + 19, letra, 9.5, '#ffffff', 700, 'middle'),
          txt(x + 30, y + h - 4, nombre, 5.6, '#3a3a44', 700)]
    return s


def frente(lang):
    es = lang == 'es'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#14204f"/><stop offset="0.55" stop-color="#213a8a"/>'
         '<stop offset="1" stop-color="#2d58b8"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>', f'<rect width="{W}" height="470" fill="url(#g)"/>']
    s += gt.pared(open(os.path.join(DOCS, f'pared-{lang}.txt')).read().splitlines(), 168, 470 - 168)
    unidades = [('A:', '1571 · IEC 8'), ('B:', '1571 · IEC 9'), ('C:', 'IEC 10'), ('D:', 'IEC 11'),
                ('M:', 'REU · GEORAM')]
    ys = [206 + i * 40 for i in range(5)]
    # el caño: de cada unidad al colector, y del colector al monitor
    s += cano(f'M140,{ys[0] + 15} L180,{ys[0] + 15} L180,{ys[-1] + 15} L140,{ys[-1] + 15}')
    for y in ys[1:-1]:
        s += cano(f'M140,{y + 15} L180,{y + 15}')
    s += cano(f'M180,{ys[2] + 15} L236,{ys[2] + 15} L236,{ys[2] + 50}')
    s.append(f'<polygon points="225,{ys[2] + 46} 247,{ys[2] + 46} 236,{ys[2] + 64}" fill="#c8d6f0" '
             f'stroke="{AO}" stroke-width="2.5"/>')
    for y, (l, n) in zip(ys, unidades):
        s += unidad(20, y, l, n, memoria=l == 'M:')
    # abajo, sobre el blanco: los comandos de todos los días
    s.append(txt(26, 500, 'Los comandos:' if es else 'The commands:', 8.4, AO, 700))
    cmds = (['DIR', 'lista' if es else 'lists'], ['COPY', 'copia' if es else 'copies'],
            ['REN', 'renombra' if es else 'renames'], ['DEL', 'borra' if es else 'deletes'],
            ['EDIT', 'escribe' if es else 'writes'], ['BASIC', 'programa' if es else 'programs'],
            ['COMPOSE', 'compone' if es else 'composes'], ['PLAY', 'toca' if es else 'plays'])
    for i, (c, d) in enumerate(cmds):
        y = 508 + i * 14.5
        s += [f'<rect x="26" y="{y}" width="44" height="11" fill="{AO}"/>',
              txt(48, y + 8.5, c, 7.6, '#ffffff', 700, 'middle'),
              f'<rect x="70" y="{y}" width="52" height="11" fill="{CIAN}" fill-opacity="0.55"/>',
              txt(73, y + 8.5, d, 7.6, AO)]
    s.append('</svg>')
    return '\n'.join(s)


def monitor(lang, salida):
    """la pantalla de VER en el monitor: el área de 80 × 25 del VDC, llevada a 4:3"""
    cap = Image.open(os.path.join(DOCS, 'img', f'{lang}-ver.png')).convert('RGB')
    area = cap.crop((108, 36, 108 + 640, 36 + 200)).resize((320, 240), Image.LANCZOS)
    tmp = os.path.join(salida, f'.tapa-{lang}.png')
    area.save(tmp)
    gt.pantalla(tmp, os.path.join(salida, f'pantalla-{lang}.png'))
    os.remove(tmp)


def tapa(lang, t):
    b = SALIDA.replace('\\', '/')
    chips = ''.join(f'<span>{c}</span>' for c in CHIPS)

    def html(rev):
        fr = (f'<section class="tapa"><img class="fondo" src="file://{b}/frente-{lang}.svg">'
              f'<img class="logo" src="file://{b}/logo.svg">'
              f'<div class="titulo">{t["titulo"]}</div><div class="subtitulo">{t["subtitulo"]}</div>'
              f'<div class="chips">{chips}</div>'
              f'<img class="monitor" src="file://{b}/pantalla-{lang}.png">'
              f'<div class="version">{t["version"]} {guia.VERSION}</div>'
              f'<div class="marca"><img src="file://{b}/ripworx.png"><div class="sub">{t["sub"]}</div></div>'
              '</section>')
        contra = open(os.path.join(DOCS, f'contratapa-{lang}.md')).read()
        dorso = (f'<section class="tapa contratapa"><img class="fondo" src="file://{b}/dorso-{lang}.svg">'
                 f'<div class="texto">{guia.pandoc(contra)}</div>'
                 f'<div class="pie"><img src="file://{b}/ripworx.png"><div class="web">ripworx.dev</div>'
                 f'<div class="rev">CMD-OS {guia.VERSION} · {rev}</div></div></section>')
        return fr, dorso
    return html


def capturas():
    """las capturas del VDC para el interior: el área de 80 × 25 (640 × 200 puntos, desde (112, 39))
    con un borde de 8 puntos, y el doble de alto, porque los puntos del VDC son el doble de altos
    que de anchos. Quedan en build/pagina/img; las originales no se tocan."""
    destino = os.path.join(SALIDA, 'pagina', 'img')
    os.makedirs(destino, exist_ok=True)
    for f in os.listdir(os.path.join(DOCS, 'img')):
        im = Image.open(os.path.join(DOCS, 'img', f)).convert('RGB').crop((104, 31, 760, 247))
        im.resize((im.width, im.height * 2), Image.NEAREST).save(os.path.join(destino, f))
    return os.path.join(SALIDA, 'pagina')


def main():
    os.makedirs(SALIDA, exist_ok=True)
    pagina = capturas()
    open(os.path.join(SALIDA, 'logo.svg'), 'w').write(logo_svg())
    gt.ripworx('#14204f', os.path.join(SALIDA, 'ripworx.png'))
    for lang in (sys.argv[1:] or ['es', 'en']):
        open(os.path.join(SALIDA, f'frente-{lang}.svg'), 'w').write(frente(lang))
        dorso = gt.fondo  # la contratapa: el degradé y la pared, como las de RUSH, con la de CMD-OS
        gt.lineas_pared = lambda l: open(os.path.join(DOCS, f'pared-{l}.txt')).read().splitlines()
        open(os.path.join(SALIDA, f'dorso-{lang}.svg'), 'w').write(dorso(True, lang))
        monitor(lang, SALIDA)
        t = TEXTOS[lang]
        guia.armar(lang, dict(textos=t, md=os.path.join(DOCS, f'guia-{lang}.md'), base=pagina,
                              css='file://' + os.path.join(AQUI, 'docs', 'guia', 'estilo.css'),
                              extra_css=CSS, tapa=tapa(lang, t), salida=SALIDA))


if __name__ == '__main__':
    main()
