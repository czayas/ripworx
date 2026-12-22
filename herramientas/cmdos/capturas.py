#!/usr/bin/env python3
"""
Saca las capturas de CMD-OS para su guía, en VICE (x128), sin tocar nada a mano.

    python3 herramientas/cmdos/capturas.py DISCO_D71 SALIDA IDIOMA [SECUENCIA...]

Arranca x128 en un Xvfb (pantalla virtual) con una 1571 en la unidad 8 y las 80 columnas, como
run-vice.ps1 del original, y sigue cada SECUENCIA (las de abajo; de entrada, todas). Las capturas
salen de la pantalla del VDC con la orden "screenshot" del monitor de VICE.

Las teclas van por el buffer del teclado (keybuf del monitor): CMD-OS lee el teclado con el
KERNAL. Mientras carga algo del disco, el emulador va en "warp" (a toda velocidad) para no
esperar; las capturas se sacan a velocidad normal.

Pasos de una secuencia:
  b:TEXTO    teclas (\\r = RETURN, \\xNN = un código PETSCII: \\x88 F7, \\x1b ESC, \\x1d derecha…)
  W:SEG      carga del disco: warp durante SEG segundos
  s:SEG      espera, a velocidad normal
  f:NOMBRE   captura: SALIDA/IDIOMA-NOMBRE.png
"""
import os
import socket
import subprocess
import sys
import time

DISCOS = {}          # discos de trabajo de una secuencia (se arman antes)

# El "Himno a la alegría" de Beethoven (dominio público), en negras: cada nota y tres renglones
# hacia abajo (COMPOSE ya baja uno solo). Teclas: Z do, X re, C mi, V fa, B sol.
ODA = ''.join(n + '\\x11' * 3 for n in 'ccvbbvcxzzxccxx')

# Las secuencias: (con REU, pasos). Los textos que se escriben cambian con el idioma.
def secuencias(es):
    notas = ('Lista de compras:\r- yerba\r- chipa\r- disquetes 5 1/4\r' if es else
             'Shopping list:\r- coffee\r- bagels\r- 5.25" floppy disks\r')
    return {
        'cargando': (False, ['W:5', 'f:cargando']),
        'arranque': (False, ['E:60', 's:1', 'f:arranque', 'b:ver\\r', 's:2', 'f:ver',
                             'b:cls\\r', 'b:dir\\r', 'W:3', 's:1', 'f:dir',
                             'b:cls\\r', 'b:mem\\r', 'E:40', 's:1', 'f:mem',
                             'b:\\x1b', 's:1', 'b:cls\\r', 'b:help\\r', 'E:40', 's:1', 'f:help', 'b:\\r', 's:1', 'f:help2']),
        'edit': (False, ['E:60', 'b:edit notes\\r', 'E:40', 's:1', 'b:' + notas, 's:3', 'f:edit',
                         'b:\\x88', 's:1', 'b:\\x1d', 's:1', 'f:edit-menu', 'b:\\x1b', 's:1',
                         'b:\\x86', 's:1', 'f:edit-guardar']),
        'basic': (False, ['E:60', 'b:basic circuit.bas\\r', 'W:10', 'E:40', 's:1', 'f:basic',
                          'b:\\x88', 's:1', 'b:\\x1d\\x1d', 's:1', 'f:basic-menu',
                          'b:\\x11\\r', 'W:6', 's:6', 'f:circuit']),
        'compose': (False, ['E:60', 'b:compose\\r', 'E:40', 's:1',
                            'b:' + ODA, 's:3', 'b:\\x89', 's:1', 'f:compose',
                            'b:\\x88', 's:1', 'f:compose-archivo', 'b:\\x1d', 's:1', 'f:compose-menu',
                            'b:\\x1b', 's:1', 'b:\\x86', 's:1', 'f:compose-guardar', 'b:oda\\r', 'W:8', 's:1',
                            'b:\\x88\\x11\\x11\\x11\\x11', 's:1', 'f:compose-salir', 'b:\\x0d', 'W:6',
                            'b:cls\\x0d', 'b:play oda\\r', 'W:3', 's:2', 'f:play']),
        'bat': (False, ['E:60', 'b:run list.bat\\r', 'E:30', 's:1', 'f:bat']),
        'reu': (True, ['E:60', 'b:format m:\\r', 's:2', 'b:' + ('s' if es else 'y'), 'W:4', 's:1',
                       'f:format', 'b:cls\\r', 'b:copy *.bas m:\\r', 'W:6', 'b:m:\\r', 'b:dir\\r', 'W:2',
                       's:1', 'f:dir-m', 'b:a:edit\\r', 'E:40', 's:1', 'b:' + notas, 's:3', 'b:\\x19', 's:2',
                       'f:sesion']),
    }


def petscii(texto):
    """texto común → PETSCII (minúsculas en el juego de mayúsculas y minúsculas), renglones con CR"""
    b = bytearray()
    for c in texto:
        o = ord(c)
        if 'a' <= c <= 'z':
            o -= 0x20
        elif 'A' <= c <= 'Z':
            o += 0x80
        elif c == '\n':
            o = 0x0D
        b.append(o)
    return bytes(b)


def preparar(original, destino, es):
    """una copia del disco, con un archivo por lotes de ejemplo (list.bat), para no tocar el original"""
    import shutil
    import tempfile
    shutil.copy(original, destino)
    bat = ('@echo off\nrem Mi primer archivo por lotes\necho Listado de programas\ndir *.cmd /w\npause\n' if es else
           '@echo off\nrem My first batch file\necho Program listing\ndir *.cmd /w\npause\n')
    tmp = tempfile.NamedTemporaryFile(delete=False)
    tmp.write(petscii(bat))
    tmp.close()
    subprocess.run(['c1541', '-attach', destino, '-write', tmp.name, 'list.bat,s'], check=True,
                   capture_output=True)
    os.remove(tmp.name)


def correr(disco, salida, idioma, nombre, reu, pasos, disp):
    env = dict(os.environ, DISPLAY=f':{disp}')
    x = subprocess.Popen(['Xvfb', f':{disp}', '-screen', '0', '1600x1200x24'], stderr=subprocess.DEVNULL)
    time.sleep(1)
    puerto = 6400 + disp
    mem = ['-reu', '-reusize', '16384', '+georam'] if reu else ['+reu', '+georam']
    v = subprocess.Popen(['x128', '-default', '-drive8type', '1571', '-8', disco, '-sidextra', '1',
                          '-sid2address', '0xd420', '-VDC16KB', '-80col', *mem,
                          '-remotemonitor', '-remotemonitoraddress', f'127.0.0.1:{puerto}'],
                         env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(4)
    mon = socket.create_connection(('127.0.0.1', puerto))
    mon.settimeout(1.0)

    def orden(o):
        mon.sendall((o + '\n').encode('latin-1'))
        try:
            while mon.recv(4096):
                pass
        except socket.timeout:
            pass
        mon.sendall(b'x\n')
        time.sleep(0.2)

    orden('warp on')
    for p in pasos:
        t, _, a = p.partition(':')
        if t == 'b':
            orden('keybuf ' + a.replace('\\r', '\\x0d').replace('\r', '\\x0d'))
            time.sleep(0.3 + 0.05 * len(a))
        elif t == 'W':
            orden('warp on')
            time.sleep(float(a))
            orden('warp off')
        elif t == 'E':
            # carga: warp hasta que la pantalla se quede quieta (dos capturas casi iguales; el
            # cursor que titila cambia unos pocos puntos), como mucho SEG segundos
            from PIL import Image, ImageChops
            orden('warp on')
            prueba = os.path.join(salida, f'.prueba-{disp}.png')
            antes, fin = None, time.time() + float(a)
            time.sleep(2)
            while time.time() < fin:
                orden(f'screenshot "{prueba}" 2')
                time.sleep(0.3)
                ahora = Image.open(prueba).convert('L')
                if antes is not None:
                    dif = ImageChops.difference(ahora, antes).point(lambda v: 255 if v > 40 else 0)
                    if sum(dif.histogram()[255:]) < 150:
                        break
                antes = ahora
                time.sleep(1.2)
            orden('warp off')
            os.remove(prueba)
        elif t == 's':
            time.sleep(float(a))
        elif t == 'f':
            orden(f'screenshot "{os.path.join(salida, f"{idioma}-{a}.png")}" 2')
    mon.sendall(b'quit\n')
    time.sleep(2)
    v.terminate()
    v.wait(10)
    x.terminate()
    print(nombre, 'listo')


def main():
    disco, salida, idioma = sys.argv[1:4]
    os.makedirs(salida, exist_ok=True)
    sec = secuencias(idioma == 'es')
    for i, n in enumerate(sys.argv[4:] or list(sec)):
        reu, pasos = sec[n]
        copia = os.path.join(os.path.abspath(salida), f'trabajo-{idioma}.d71')
        preparar(disco, copia, idioma == 'es')
        correr(copia, os.path.abspath(salida), idioma, n, reu, pasos, int(os.environ.get('PANTALLA', 95)) + i)
        os.remove(copia)


if __name__ == '__main__':
    main()
