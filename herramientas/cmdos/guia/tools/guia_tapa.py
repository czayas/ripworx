#!/usr/bin/env python3
"""
(Copia de tools/guia_tapa.py de czayas/rush, commit 58796bd, sin cambios: la guía de CMD-OS usa
el degradé, la pared, el caño, el monitor y el logo de RIPworx.)

guia_tapa.py — arma los dibujos de la tapa y la contratapa de la Guía del usuario de RUSH 64:

    python3 tools/guia_tapa.py [SALIDA]          (de entrada, build/guia)

Genera:
  logo.svg        el logo de Carlos (docs/guia/img/rush-logo.png) pasado a vector, fondo
                  transparente (logo_svg(True) le agrega un "64" con el mismo estilo de líneas)
  frente-<idioma>.svg  el fondo de la tapa: degradé azul con una pared de texto de terminal (una
                  sesión verdadera de RUSH 64, docs/guia/pared-<idioma>.txt), una tubería (pipe)
                  de caño, con válvulas (ls | grep | sort | wc), que entra en el monitor, y abajo,
                  sobre el blanco, el árbol de directorios de RUSH
  dorso-<idioma>.svg   el fondo de la contratapa, con la misma terminal
  pantalla.png    una captura de RUSH en un monitor, inclinada y con sombra

Los textos de la tapa (título, contratapa) los pone la hoja de estilo (docs/guia/estilo.css), con
las fuentes de docs/guia/fuentes. Evoca la tapa de la "Commodore 64 User's Guide" (1982) en la
composición (azul arriba, blanco abajo, la máquina inclinada, la marca abajo a la derecha), pero
el dibujo es propio y de Unix; no usa ningún logo ni foto de Commodore.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, 'build', 'guia')
LOGO = os.path.join(RAIZ, 'docs', 'guia', 'img', 'rush-logo.png')
RIPWORX = os.path.join(RAIZ, 'docs', 'guia', 'img', 'ripworx-logo.png')

# la página: 15,9 × 23,5 cm, como la guía original (451 × 666 puntos)
W, H = 451, 666

# los colores del logo (normalizados)
ROJO, NARANJA, AMARILLO = '#d50000', '#f17300', '#f0e504'
CELESTE, AZUL, VIOLETA = '#1893de', '#0804b4', '#a20ad6'
ARCOIRIS = [ROJO, NARANJA, AMARILLO, CELESTE, AZUL, VIOLETA]
FRANJA = '#2f5fbf'
AZUL_OSC = '#14204f'


def color_cercano(c):
    """el color del logo más parecido a c (r, g, b); blanco si es claro"""
    if min(c) > 200:
        return '#ffffff'
    mejor, dist = None, 1e9
    for h in ARCOIRIS:
        r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
        d = (r - c[0]) ** 2 + (g - c[1]) ** 2 + (b - c[2]) ** 2
        if d < dist:
            mejor, dist = h, d
    return mejor


def vectorizar():
    """las líneas del logo como rectángulos (x, y, ancho, alto, color), en píxeles de la imagen"""
    a = np.array(Image.open(LOGO).convert('RGB')).astype(int)
    lit = a.max(axis=2) > 80
    filas = lit.any(axis=1)
    bandas, y = [], 0
    while y < len(filas):
        if filas[y]:
            s = y
            while y < len(filas) and filas[y]:
                y += 1
            bandas.append((s, y))
        y += 1
    rects = []
    for y0, y1 in bandas:
        ym = (y0 + y1) // 2
        f, x = lit[ym], 0
        while x < len(f):
            if f[x]:
                s = x
                while x < len(f) and f[x]:
                    x += 1
                c = np.median(a[ym, s + 3:x - 3], axis=0).astype(int)
                rects.append([s, y0, x - s, y1 - y0, color_cercano(c)])
            x += 1
    return rects, bandas


# el "64" con la misma grilla del logo: 6 filas (como la h) y módulos de medio trazo
SEIS = ['  ####',
        '##    ',
        '##### ',
        '##  ##',
        '##  ##',
        ' #### ']
CUATRO = ['##  ##',
          '##  ##',
          ' #####',
          '    ##',
          '    ##',
          '    ##']


def logo_svg(con_64=False):
    rects, bandas = vectorizar()
    # la grilla: 6 filas de 3 líneas; módulo horizontal = medio trazo
    xs = sorted(r[0] for r in rects)
    mod = 90.5                      # medio trazo, medido en la imagen (329, 419.5, 510...)
    lineas = [(y0, y1 - y0) for y0, y1 in bandas]   # 18 líneas: fila = i // 3
    x_fin = max(r[0] + r[2] for r in rects)
    x0 = x_fin + 2.2 * mod          # el 64 empieza después de los labios, con un espacio
    for d, glifo in enumerate((SEIS, CUATRO) if con_64 else ()):
        for fila, patron in enumerate(glifo):
            col = ARCOIRIS[fila]
            for k in range(3):
                y, h = lineas[fila * 3 + k]
                c = 0
                while c < len(patron):
                    if patron[c] == '#':
                        s = c
                        while c < len(patron) and patron[c] == '#':
                            c += 1
                        rects.append([x0 + (d * 7.5 + s) * mod, y, (c - s) * mod, h, col])
                    c += 1
    minx = min(r[0] for r in rects)
    miny = min(r[1] for r in rects)
    maxx = max(r[0] + r[2] for r in rects)
    maxy = max(r[1] + r[3] for r in rects)
    w, h = maxx - minx, maxy - miny
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
              f'width="{w:.1f}" height="{h:.1f}">']
    for x, y, rw, rh, c in rects:
        partes.append(f'<rect x="{x - minx:.1f}" y="{y - miny:.1f}" width="{rw:.1f}" '
                      f'height="{rh:.1f}" fill="{c}"/>')
    partes.append('</svg>')
    return '\n'.join(partes)


# la pared de texto de la terminal: una sesión verdadera de RUSH 64 (docs/guia/pared-<idioma>.txt,
# sacada de VICE con tools/guia_pared.py)
def lineas_pared(lang):
    return open(os.path.join(RAIZ, 'docs', 'guia', f'pared-{lang}.txt')).read().splitlines()


def pared(lineas, y0, alto, desde=0, tam=5.8, cols=3):
    """el texto de la sesión en columnas (como pantallas de 40 columnas una al lado de la otra),
    muy tenue, recortado a la franja azul"""
    s = [f'<clipPath id="cp"><rect x="0" y="{y0}" width="{W}" height="{alto}"/></clipPath>',
         f'<g clip-path="url(#cp)" font-family="JBMono, DejaVu Sans Mono" font-size="{tam}" '
         'fill="#9fc0ff" fill-opacity="0.22">']
    paso = tam * 1.32
    por_col = int(alto / paso) + 1
    i = desde
    for c in range(cols):
        x = 10 + c * (W - 10) / cols
        for f in range(por_col):
            t = lineas[i % len(lineas)]
            t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            s.append(f'<text x="{x:.1f}" y="{y0 + tam + f * paso:.1f}" xml:space="preserve">{t}</text>')
            i += 1
    s.append('</g>')
    return s


def camino(pts, r):
    """el recorrido como trazo de SVG, con las esquinas redondeadas (codos de radio r)"""
    d = f'M{pts[0][0]},{pts[0][1]}'
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]

        def hacia(a, b, dist):
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = math.hypot(dx, dy)
            return (a[0] + dx / n * dist, a[1] + dy / n * dist)
        a, b = hacia(p1, p0, r), hacia(p1, p2, r)
        d += f' L{a[0]:.1f},{a[1]:.1f} Q{p1[0]},{p1[1]} {b[0]:.1f},{b[1]:.1f}'
    return d + f' L{pts[-1][0]},{pts[-1][1]}'


def largo_hasta(pts, q):
    """la distancia a lo largo del recorrido hasta el punto q (que está sobre él)"""
    tot = 0
    for a, b in zip(pts, pts[1:]):
        if (min(a[0], b[0]) - .1 <= q[0] <= max(a[0], b[0]) + .1 and
                min(a[1], b[1]) - .1 <= q[1] <= max(a[1], b[1]) + .1):
            return tot + math.hypot(q[0] - a[0], q[1] - a[1])
        tot += math.hypot(b[0] - a[0], b[1] - a[1])
    return tot


def punto(pts, dist):
    """el punto del recorrido a esa distancia, con la dirección del tramo"""
    for a, b in zip(pts, pts[1:]):
        largo = math.hypot(b[0] - a[0], b[1] - a[1])
        if dist <= largo:
            t = dist / largo
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (b[0] - a[0]) / largo, (b[1] - a[1]) / largo
        dist -= largo
    return pts[-1], 1, 0


def tubo():
    """la tubería (pipe) de Unix como un caño de verdad: con volumen, codos redondeados, una unión
    (brida) entre estación y estación, y las estaciones como válvulas con el comando"""
    d = camino(RECORRIDO, 26)
    s = [f'<path d="{d}" fill="none" stroke="{AZUL_OSC}" stroke-width="15" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#c8d6f0" stroke-width="11" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" '
         'transform="translate(-1.6,-1.6)"/>']
    ds = [largo_hasta(RECORRIDO, p) for p, _ in ESTACIONES]
    for i in range(len(ds) - 1):
        (x, y), ux, uy = punto(RECORRIDO, (ds[i] + ds[i + 1]) / 2)
        ang = math.degrees(math.atan2(uy, ux))
        s.append(f'<rect x="{x - 2.5:.1f}" y="{y - 10:.1f}" width="5" height="20" rx="1.2" fill="#e9eff9" '
                 f'stroke="{AZUL_OSC}" stroke-width="1.6" transform="rotate({ang:.0f} {x:.1f} {y:.1f})"/>')
    for (x, y), cmd in ESTACIONES:
        tam = 8 if len(cmd) < 4 else 6.8
        s.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#ffffff" stroke="{AZUL_OSC}" stroke-width="3.2"/>')
        s.append(f'<circle cx="{x}" cy="{y}" r="13.5" fill="none" stroke="#9fb4dc" stroke-width="0.8"/>')
        s.append(f'<text x="{x}" y="{y + tam * 0.33:.1f}" text-anchor="middle" '
                 f'font-family="JBMono, DejaVu Sans Mono" font-weight="700" font-size="{tam}" '
                 f'fill="{AZUL_OSC}">{cmd}</text>')
    return s


# el recorrido de la tubería en la tapa y sus "estaciones": una línea de comandos unidos por |
RECORRIDO = [(-10, 410), (70, 410), (70, 218), (300, 218), (300, 330), (470, 330)]
ESTACIONES = [((70, 322), 'ls'), ((70, 248), 'grep'), ((185, 218), 'sort'), ((300, 268), 'wc')]


ARBOL_PASO = 10.8       # la distancia entre las líneas del árbol


def arbol(lang):
    """el árbol de directorios de la carpeta de RUSH, como lo dibuja tree (una parte)"""
    return ['/8', '├── bin', '├── etc', f'│   └── motd.{lang}', '├── home', '│   ├── .rushrc',
            '│   └── readme', '├── usr', '│   └── man', '└── rush64']     # /bin vacía desde la 0.12.0


def fondo(dorso, lang):
    """el fondo de la tapa (dorso=False) o la contratapa (dorso=True)"""
    azul_hasta = 470
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#14204f"/><stop offset="0.55" stop-color="#213a8a"/>'
         '<stop offset="1" stop-color="#2d58b8"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<rect width="{W}" height="{azul_hasta}" fill="url(#g)"/>']
    if dorso:
        s += pared(lineas_pared(lang), 250, azul_hasta - 250, desde=40)   # debajo del texto
        s.append('</svg>')
        return '\n'.join(s)
    # la pared de texto de la terminal y la tubería del arco iris, con sus estaciones
    s += pared(lineas_pared(lang), 168, azul_hasta - 168)
    s += tubo()
    # abajo, sobre el blanco: el árbol de directorios de RUSH, como lo dibuja tree
    lineas = arbol(lang)
    paso = ARBOL_PASO
    s.append('<g font-family="JBMono, DejaVu Sans Mono" font-size="8.4" fill="#14204f">')
    for i, t in enumerate(lineas):
        s.append(f'<text x="26" y="{500 + i * paso:.1f}" xml:space="preserve">{t}</text>')
    s.append('</g>')
    y = 500 + len(lineas) * paso - 6.4
    s.append(f'<rect x="26" y="{y:.1f}" width="5.2" height="9" fill="#14204f"/>')   # el cursor
    s.append('</svg>')
    return '\n'.join(s)


def pantalla(captura, salida):
    """la captura de RUSH en un monitor: escala ×4 sin suavizar, marco, inclinación y sombra"""
    cap = Image.open(captura).convert('RGB')
    cap = cap.resize((cap.width * 4, cap.height * 4), Image.NEAREST)
    m = 70
    mon = Image.new('RGBA', (cap.width + 2 * m, cap.height + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(mon)
    d.rounded_rectangle([0, 0, mon.width - 1, mon.height - 1], 60, fill=(48, 46, 52, 255))
    d.rounded_rectangle([14, 14, mon.width - 15, mon.height - 15], 50, fill=(70, 68, 76, 255))
    d.rounded_rectangle([m - 12, m - 12, m + cap.width + 11, m + cap.height + 11], 30, fill=(16, 16, 18, 255))
    mascara = Image.new('L', cap.size, 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, cap.width - 1, cap.height - 1], 26, fill=255)
    mon.paste(cap, (m, m), mascara)
    # un brillo suave arriba, como el vidrio
    brillo = Image.new('RGBA', cap.size, (255, 255, 255, 0))
    bd = ImageDraw.Draw(brillo)
    for i in range(cap.height // 2):
        bd.line([(0, i), (cap.width, i)], fill=(255, 255, 255, int(22 * (1 - i / (cap.height / 2)))))
    mon.alpha_composite(Image.composite(brillo, Image.new('RGBA', cap.size, (0, 0, 0, 0)), mascara), (m, m))
    mon = mon.rotate(-11, resample=Image.BICUBIC, expand=True)
    # sombra
    pad = 90
    lienzo = Image.new('RGBA', (mon.width + 2 * pad, mon.height + 2 * pad), (0, 0, 0, 0))
    sombra = Image.new('RGBA', lienzo.size, (0, 0, 0, 0))
    alfa = mon.split()[3].point(lambda a: int(a * 0.55))
    sombra.paste(Image.new('RGBA', mon.size, (5, 10, 30, 255)), (pad + 30, pad + 45), alfa)
    sombra = sombra.filter(ImageFilter.GaussianBlur(28))
    lienzo.alpha_composite(sombra)
    lienzo.alpha_composite(mon, (pad, pad))
    lienzo.save(salida)


def ripworx(color, salida):
    """el logo de RIPworx (blanco sobre transparente) en otro color, para el fondo blanco"""
    im = Image.open(RIPWORX).convert('RGBA')
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    a = np.array(im)
    # lo claro se ve; la sombra gris del dibujo queda como un tono más claro del mismo color
    luz = a[..., :3].mean(axis=2) / 255.0
    out = np.zeros_like(a)
    out[..., 0] = r + (255 - r) * (1 - luz) * 0.35
    out[..., 1] = g + (255 - g) * (1 - luz) * 0.35
    out[..., 2] = b + (255 - b) * (1 - luz) * 0.35
    out[..., 3] = a[..., 3]
    Image.fromarray(out.astype('uint8')).save(salida)


def main():
    os.makedirs(SALIDA, exist_ok=True)
    open(os.path.join(SALIDA, 'logo.svg'), 'w').write(logo_svg())
    ripworx('#14204f', os.path.join(SALIDA, 'ripworx.png'))
    for lang in ('es', 'en'):
        open(os.path.join(SALIDA, f'frente-{lang}.svg'), 'w').write(fondo(False, lang))
        open(os.path.join(SALIDA, f'dorso-{lang}.svg'), 'w').write(fondo(True, lang))
        cap = os.path.join(RAIZ, 'docs', 'guia', 'img', f'{lang}-tapa.png')
        if not os.path.exists(cap):
            cap = os.path.join(RAIZ, 'docs', 'manual', 'img', f'{lang}-rushfetch.png')
        pantalla(cap, os.path.join(SALIDA, f'pantalla-{lang}.png'))
    print(SALIDA)


if __name__ == '__main__':
    main()
