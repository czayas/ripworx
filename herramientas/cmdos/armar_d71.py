#!/usr/bin/env python3
"""
Arma las imágenes de disco de CMD-OS (de Oscar Flor) en Linux.

Es una traducción fiel a Python de build.ps1, tools/make-cmd-program.ps1 y
tools/make-boot-sector.ps1 del repositorio original (github.com/odflor/cmdos), que solo
corren en Windows con PowerShell. No cambia nada del programa: compila las mismas fuentes,
con las mismas opciones, en el mismo orden, y escribe los mismos archivos en el disco.

No arma el disco de música (music.d71) del original: lleva transcripciones de canciones
con derechos de terceros y no lo distribuimos.

Uso:
    python3 herramientas/cmdos/armar_d71.py RUTA_AL_REPO_CMDOS [en] [es]
Deja build/cmd-os.d71 (inglés) y build/cmd-os-es.d71 (español) dentro del repo de CMD-OS.
Necesita cc65 (cl65) y c1541 de VICE en el PATH.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys


def correr(*args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stdout + r.stderr)
        raise SystemExit(f'Falló: {" ".join(map(str, args[:4]))} …')
    return r.stdout


def etiqueta(lbl, simbolo):
    """Dirección de un símbolo en un archivo de etiquetas de ld65 (-Ln)."""
    texto = open(lbl).read()
    m = re.search(r'(?m)^al ([0-9A-Fa-f]+) \.' + re.escape(simbolo) + r'\s*$', texto)
    if not m:
        raise SystemExit(f'Falta {simbolo} en {lbl}.')
    return int(m.group(1), 16)


def programa_cmd(entrada, salida, ram, idioma, conservar_pantalla=False, carga=0x1000):
    """make-cmd-program.ps1: antepone la cabecera CMDP v1 de 16 bytes."""
    datos = open(entrada, 'rb').read()
    if not datos:
        raise SystemExit(f'El programa {entrada} está vacío.')
    if not len(datos) <= ram <= 0xB000:
        raise SystemExit('La reserva de RAM debe cubrir el ejecutable y caber en el banco.')
    banderas = 0x02 | (0x04 if conservar_pantalla else 0)
    cab = bytes([0x43, 0x4D, 0x44, 0x50, 1, banderas, carga & 0xFF, carga >> 8, 0, 0,
                 len(datos) & 0xFF, (len(datos) >> 8) & 0xFF, 1, ram & 0xFF, ram >> 8, idioma])
    open(salida, 'wb').write(cab + datos)


def sector_de_arranque(disco, sector):
    """make-boot-sector.ps1: pone el sector de autoarranque en la pista 1, sector 0."""
    img = bytearray(open(disco, 'rb').read())
    sec = open(sector, 'rb').read()
    if len(img) != 349696 or len(sec) != 256:
        raise SystemExit('Se requiere una imagen D71 y un sector de 256 bytes.')
    bam = 17 * 21 * 256 + 4
    if not img[bam + 1] & 1:
        raise SystemExit('La pista 1, sector 0 ya está ocupada.')
    img[bam] -= 1
    img[bam + 1] &= 0xFE
    img[:256] = sec
    open(disco, 'wb').write(img)


def armar(raiz, idioma):
    j = lambda *p: os.path.join(raiz, *p)
    dir_img = j('build')
    dir_b = dir_img if idioma == 'en' else j('build', 'es')
    id_idioma = 1 if idioma == 'en' else 2
    loc = [] if idioma == 'en' else ['-D', 'CMDOS_SPANISH']
    disco = j('build', 'cmd-os.d71' if idioma == 'en' else 'cmd-os-es.d71')
    b = lambda n: os.path.join(dir_b, n)
    os.makedirs(dir_b, exist_ok=True)
    cl65 = shutil.which('cl65')

    for drv in ('reu', 'geo'):
        correr(cl65, '-t', 'c128', '-C', j('cfg', 'cmdos-expanded.cfg'), '-o', b(f'{drv}.drv'),
               j('src', 'kernel', f'expanded-{drv}.s'))
    reu_t = os.path.getsize(b('reu.drv')) - 2
    geo_t = os.path.getsize(b('geo.drv')) - 2

    # Marca de compilación: igual que el original, un resumen de todas las fuentes.
    otro = 'es.h' if id_idioma == 1 else 'en.h'
    entradas = []
    for base in (j('src'), j('cfg')):
        for d, _, archivos in os.walk(base):
            for a in archivos:
                if os.path.splitext(a)[1] in ('.c', '.h', '.s', '.cfg', '.inc') and a != otro:
                    entradas.append(os.path.join(d, a))
    entradas.sort(key=str.lower)
    huella = ''.join(hashlib.sha256(open(f, 'rb').read()).hexdigest().upper() for f in entradas)
    huella += hashlib.sha256(open(cl65, 'rb').read()).hexdigest().upper()
    marca = hashlib.sha256(huella.encode('ascii')).hexdigest().upper()[:8]

    programa, mapa, lbl_k = b('kernel.prg'), b('boot.map'), b('kernel.lbl')
    correr(cl65, '-t', 'c128', '-Or', *loc, '-D', 'CMDOS_DISPLAY_BOX', '-D', f'CMDOS_BUILD_TAG=0x{marca}UL',
           '-C', j('cfg', 'cmdos.cfg'), '-m', mapa, '-Ln', lbl_k, '-o', programa,
           j('src', 'runtime', 'cmdos-crt0.s'), j('src', 'cmdos.c'), j('src', 'lib', 'cmdosk-tui.c'),
           *[j('src', 'kernel', f) for f in (
               'cmdosk-dispatch.c', 'cmdosk-disk.c', 'cmdosk-directory.c', 'cmdosk-copy.c',
               'cmdosk-swap.c', 'cmdosk-sessions.c', 'cmdosk-bank1.c', 'bank1-gate.s',
               'reu-volume.c', 'vdc-probe.s')])

    shell_ini = etiqueta(lbl_k, '_cmdos_shell_start')
    hist_ini = etiqueta(lbl_k, '_cmdos_shell_history')
    pila_sup = etiqueta(lbl_k, '_cmdos_kernel_stack_top')
    pila_ini = hist_ini + 0x50
    base_shell = '-D,__SHELL_START__=0x%04X' % shell_ini
    sonda = b('ramprobe.prg')
    correr(cl65, '-t', 'c128', '-Wl', base_shell, '-C', j('cfg', 'cmdos-probe.cfg'), '-o', sonda,
           j('src', 'runtime', 'expanded-probe.s'), j('src', 'kernel', 'reu.s'),
           j('src', 'runtime', 'geo-probe.s'))
    sonda_t = os.path.getsize(sonda) - 2
    shell = b('shell.raw')
    correr(cl65, '-t', 'c128', '-O', *loc, '-Wl', base_shell, '-Wl', '-D,__STACKSIZE__=0x0380',
           '-C', j('cfg', 'cmdos-shell.cfg'), '-o', shell,
           j('src', 'apps', 'shell.c'), j('src', 'runtime', 'cmdos-app-crt0.s'))
    shell_t = os.path.getsize(shell)
    open(b('shell.bin'), 'wb').write(bytes([id_idioma]) + open(shell, 'rb').read())

    kernel_t = os.path.getsize(programa) - 2
    correr(cl65, '-t', 'c128', '-O', *loc, '-D', f'KERNEL_IMAGE_SIZE={kernel_t}', '-D', f'SHELL_IMAGE_SIZE={shell_t}',
           '-D', 'CMDOS_SHELL_START=0x%04Xu' % shell_ini,
           '-D', f'REU_DRIVER_SIZE={reu_t}', '-D', f'GEO_DRIVER_SIZE={geo_t}', '-D', f'EXPANDED_PROBE_SIZE={sonda_t}',
           '-C', j('cfg', 'cmdos-boot.cfg'), '-o', b('boot.prg'),
           j('src', 'runtime', 'cmdos-boot-crt0.s'), j('src', 'kernel', 'cmdosk-keyboard.s'),
           j('src', 'runtime', 'cmdos-boot.c'))

    # Tabla de memoria para la aplicación MEM, sacada del mapa del kernel.
    texto = open(mapa).read()
    tabla = re.search(r'(?ms)^Segment list:\s*\r?\n(.*?)^Exports list', texto).group(1)
    segs = re.findall(r'(?m)^([A-Z][A-Z0-9_]*)[ \t]+([0-9A-F]{6})[ \t]+([0-9A-F]{6})[ \t]+([0-9A-F]{6})[ \t]+[0-9A-F]{5}\s*$', tabla)
    if 'STARTUP' not in [s[0] for s in segs]:
        raise SystemExit('No se pudo leer la tabla de segmentos de boot.map.')
    filas = []
    for nombre, ini, fin, tam in segs:
        if nombre != 'LOADADDR' and tam != '000000':
            if int(fin, 16) >= shell_ini:
                raise SystemExit(f'El segmento {nombre} invade la zona del intérprete.')
            filas.append('    { "%s", 0x%s, 0x%s, 0 },' % (nombre, ini, fin))
    filas += ['    { TXT_MEM_VIC_BACKUP, 0x0400, 0x05F6, 0 },',
              '    { "M: DRV", 0x1300, 0x13FF, 0 },',
              '    { TXT_MEM_SHELL_WINDOW, 0x%04X, 0x%04X, 0 },' % (shell_ini, hist_ini - 1),
              '    { "HISTORY", 0x%04X, 0x%04X, 0 },' % (hist_ini, pila_ini - 1),
              '    { TXT_MEM_KERNEL_STACK, 0x%04X, 0x%04X, 0 },' % (pila_ini, pila_sup - 1),
              '    { TXT_MEM_FREE, 0x%04X, 0xBFFF, 1 },' % pila_sup]
    filas.sort(key=lambda f: int(re.search(r'0x([0-9A-F]+)', f).group(1), 16))
    open(b('cmdos-memory.inc'), 'w', newline='\r\n').write('\n'.join(filas) + '\n')

    tui = j('src', 'lib', 'cmdosk-tui.c')
    dialogos = j('src', 'lib', 'tui-service.c')
    menus = [j('src', 'lib', f) for f in ('cmdosk-menu.c', 'cmdosk-picker.c', 'cmdosk-picker-filter.s')]
    musica, sid = j('src', 'apps', 'music.c'), j('src', 'apps', 'sidplayer.c')
    crt1, cfg1 = j('src', 'runtime', 'cmdos-bank1-crt0.s'), j('cfg', 'cmdos-app-bank1.cfg')

    for app in ('hello', 'mem', 'copy', 'chkdsk', 'help', 'run128', 'run64'):
        fuente, extra, flags = j('src', 'apps', f'{app}.c'), [], []
        if app == 'help':
            extra.append(tui)
        if app == 'chkdsk':
            extra.append(j('src', 'apps', 'chkdsk-reu.c'))
        if app in ('run128', 'run64'):
            fuente = j('src', 'apps', 'run-native.c')
            extra.append(j('src', 'runtime', f'cmdos-native{app[3:]}.s'))
            if app == 'run64':
                flags = ['-D', 'CMDOS_RUN64']
        correr(cl65, '-t', 'c128', '-O', *loc, *flags, '-Wa', '-D,CMDOS_APP_INITLIB=1', '-I', dir_b,
               '-C', cfg1, '-Ln', b(f'{app}.lbl'), '-o', b(f'{app}.raw'), fuente, crt1, *extra)
        programa_cmd(b(f'{app}.raw'), b(f'{app}.cmd'), etiqueta(b(f'{app}.lbl'), '__APP_STACK_TOP__') - 0x1000,
                     id_idioma, conservar_pantalla=True)

    for app in ('edit', 'compose', 'basic', 'basrun', 'play'):
        fuente = j('src', 'apps', f'{app}.c')
        extra, enlace, flags, conservar = [j('src', 'apps', 'file-progress.c')], [], [], False
        if app == 'compose':
            extra += [musica, sid]
            enlace = ['-Wl', '-D,__STACKSIZE__=0x0200']
        elif app == 'edit':
            enlace = ['-Wl', '-D,__STACKSIZE__=0x01C0']
        elif app == 'basic':
            fuente = j('src', 'apps', 'edit.c')
            flags = ['-D', 'CMDOS_BASIC_EDITOR']
            extra += [j('src', 'apps', 'basic-compile.c'), j('src', 'apps', 'basic-vm.c')]
        elif app == 'play':
            extra = [musica, sid]
            flags = ['-D', 'MUS_PLAYER']
            enlace = ['-Wl', '-D,__STACKSIZE__=0x0200']
            conservar = True
        else:
            extra = [j('src', 'apps', 'basic-vm.c')]
        extra.append(tui)
        if app in ('edit', 'basic', 'compose'):
            extra += [dialogos] + menus
            flags += ['-D', 'CMDOS_DISPLAY_BOX']
        correr(cl65, '-t', 'c128', '-O', *loc, *enlace, *flags, '-C', cfg1, '-Ln', b(f'{app}.lbl'),
               '-o', b(f'{app}.raw'), fuente, crt1, *extra)
        programa_cmd(b(f'{app}.raw'), b(f'{app}.cmd'), etiqueta(b(f'{app}.lbl'), '__APP_STACK_TOP__') - 0x1000,
                     id_idioma, conservar_pantalla=conservar)

    correr(cl65, '-t', 'c128', '-C', j('cfg', 'cmdos-boot-sector.cfg'), '-o', b('boot-sector.bin'),
           j('src', 'runtime', 'cmdos-boot-sector.s'))

    if os.path.exists(disco):
        os.remove(disco)
    correr('c1541', '-format', 'cmd-os,co', 'd71', disco)
    sector_de_arranque(disco, b('boot-sector.bin'))
    escribir = [('boot.prg', 'boot'), ('kernel.prg', 'kernel'), ('shell.bin', 'shell'),
                ('ramprobe.prg', 'ramprobe'), ('reu.drv', 'reu.drv'), ('geo.drv', 'geo.drv')]
    escribir += [(f'{a}.cmd', f'{a}.cmd') for a in
                 ('hello', 'mem', 'chkdsk', 'copy', 'help', 'run128', 'run64', 'edit', 'compose', 'basic', 'basrun')]
    args = ['c1541', '-attach', disco]
    for origen, nombre in escribir:
        args += ['-write', b(origen), nombre]
        if nombre == 'basrun.cmd':
            args += ['-write', j('examples', 'basic', 'circuit.bas'), 'circuit.bas',
                     '-write', j('examples', 'basic', 'sky-arc.bas'), 'sky-arc.bas']
    args += ['-write', b('play.cmd'), 'play.cmd']
    correr(*args)

    # c1541 escribe todo como PRG; las fuentes BASIC van como SEQ, como en el original.
    img = bytearray(open(disco, 'rb').read())
    faltan = {'CIRCUIT.BAS', 'SKY-ARC.BAS'}
    pista18, sector, vistos = 357 * 256, 1, set()
    while sector not in vistos and 0 < sector < 19:
        vistos.add(sector)
        bloque = pista18 + sector * 256
        for ranura in range(8):
            e = bloque + ranura * 32 + 2
            if img[e] != 0x82:
                continue
            nombre = img[e + 3:e + 19].decode('latin-1').rstrip('\xa0')
            if nombre in faltan:
                img[e] = 0x81
                faltan.discard(nombre)
        if img[bloque] != 18:
            break
        sector = img[bloque + 1]
    if faltan:
        raise SystemExit(f'Faltan fuentes BASIC en el directorio: {faltan}')
    open(disco, 'wb').write(img)
    print('Imagen creada:', disco)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for i in (sys.argv[2:] or ['en', 'es']):
        armar(os.path.abspath(sys.argv[1]), i)
