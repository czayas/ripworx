#!/usr/bin/env python3
"""
Les cambia el nombre a algunos programas y pone el autoarranque de la Commodore 128 en los discos del Seong Je Pack (pedido de Carlos,
22/12/2026), sin tocar los programas.

    python3 herramientas/seongjepack/autoarranque.py CARPETA

CARPETA es la del pack (con los discos ya con sus nombres nuevos). Los dos discos del ajedrez ya
traen el suyo, de Seong Je, y quedan como están.

Al encenderse (o con BOOT), la C128 lee la pista 1, sector 0. Si empieza con "CBM", lo carga en
$0B00, muestra "BOOTING <mensaje>..." y ejecuta el código que sigue al mensaje y al nombre de
archivo (vacío aquí). Nuestro código es el de siempre de los "boot makers": le pasa al BASIC 7 la
orden RUN"<programa>" con LDX/LDY y salta a $AFA5, que la ejecuta como si se hubiera escrito.
$AFA5 salta a $4DCD, que pone X/Y en el puntero del texto ($3D/$3E) y llama a CHRGET, que avanza
un byte antes de leer: por eso X/Y apuntan al byte anterior a la orden (si no, se salta la R y
BASIC responde ?SYNTAX ERROR). La orden se convierte en tokens ahí mismo, así que va en letras.

Si el sector está libre, se escribe y se marca ocupado en el BAM. Si está ocupado (Asalto
Vectorial), se arma un disco nuevo con el mismo nombre e identificador, el sector de arranque, y
los mismos archivos copiados byte por byte. Al final se comprueba que cada archivo quedó igual.
"""
import os
import subprocess
import sys
import tempfile

# Nombres más claros para los programas que se cargan a mano (pedido de Carlos, 22/12/2026). Solo
# los que ningún otro archivo busca por su nombre: astronaut, u-boat y el ajedrez se cargan entre
# ellos (y el ajedrez desde el sector de arranque de Seong Je), y quedan como están.
RENOMBRAR = {
    'asalto-vectorial.d64': ('asalto6', 'asalto vectorial'),
    'cavernaut.d64': ('cavernaut4', 'cavernaut'),
    'galaxia.d64': ('galaxia128d', 'galaxia'),
    'space-attack-ii.d64': ('space attack24', 'space attack ii'),
    'extra-kaleido80-solar.d64': ('k80-solar', 'kaleido80 solar'),
}

# disco → (mensaje de BOOTING, programa a correr; con los nombres nuevos)
DISCOS = {
    'asalto-vectorial.d64': ('ASALTO VECTORIAL', 'asalto vectorial'),
    'astronaut.d64': ('ASTRONAUT', 'astronaut'),
    'cavernaut.d64': ('CAVERNAUT', 'cavernaut'),
    'galaxia.d64': ('GALAXIA', 'galaxia'),
    'space-attack-ii.d64': ('SPACE ATTACK II', 'space attack ii'),
    'star-rift.d64': ('STAR RIFT', 'star rift'),
    'u-boat.d64': ('U-BOAT', 'uboat'),
    'extra-kaleido80-solar.d64': ('KALEIDO80 SOLAR', 'kaleido80 solar'),
}
BAM = 0x16500          # pista 18, sector 0 de un D64


def petscii(t):
    """las minúsculas de un nombre de archivo son las letras sin SHIFT: $41-$5A en PETSCII"""
    return t.upper().encode('ascii')


def sector(mensaje, programa):
    codigo_en = 0x0B00 + 7 + len(mensaje) + 1 + 1           # CBM, 4 bytes, mensaje+0, nombre vacío+0
    orden_en = codigo_en + 7                                 # después de LDX #, LDY #, JMP (2+2+3)
    puntero = orden_en - 1               # $AFA5 ($4DCD) llama a CHRGET, que avanza antes de leer
    s = bytearray(b'CBM') + bytes(4) + petscii(mensaje) + b'\0' + b'\0'
    s += bytes([0xA2, puntero & 0xFF, 0xA0, puntero >> 8, 0x4C, 0xA5, 0xAF])   # LDX, LDY, JMP $AFA5
    s += b'RUN"' + petscii(programa) + b'"\0'
    assert len(s) <= 256
    return bytes(s) + bytes(256 - len(s))


def archivos(disco):
    """los archivos del disco: (nombre, tipo, contenido)"""
    salida = subprocess.run(['c1541', '-attach', disco, '-list'], capture_output=True, text=True).stdout
    res = []
    with tempfile.TemporaryDirectory() as tmp:
        for l in salida.splitlines()[1:]:
            if '"' not in l:
                continue
            nombre = l.split('"')[1]
            tipo = l.split('"')[2].split()[0]
            dest = os.path.join(tmp, 'f')
            subprocess.run(['c1541', '-attach', disco, '-read', f'{nombre},{tipo[0]}', dest],
                           capture_output=True, check=True)
            res.append((nombre, tipo, open(dest, 'rb').read()))
    return res


def poner(disco, mensaje, programa):
    img = bytearray(open(disco, 'rb').read())
    antes = archivos(disco)
    if not img[BAM + 5] & 1:                     # pista 1, sector 0 ocupado: disco nuevo
        nombre = bytes(img[BAM + 0x90:BAM + 0xA0]).rstrip(b'\xa0').decode('latin-1').lower()
        ident = bytes(img[BAM + 0xA2:BAM + 0xA4]).decode('latin-1').lower()
        with tempfile.TemporaryDirectory() as tmp:
            nuevo = os.path.join(tmp, 'n.d64')
            subprocess.run(['c1541', '-format', f'{nombre},{ident}', 'd64', nuevo], capture_output=True, check=True)
            n = bytearray(open(nuevo, 'rb').read())
            n[BAM + 4] -= 1
            n[BAM + 5] &= 0xFE                    # el sector de arranque, reservado antes de copiar
            open(nuevo, 'wb').write(n)
            args = ['c1541', '-attach', nuevo]
            for i, (nom, tipo, datos) in enumerate(antes):
                f = os.path.join(tmp, f'{i}')
                open(f, 'wb').write(datos)
                args += ['-write', f, f'{nom},{tipo[0]}']
            subprocess.run(args, capture_output=True, check=True)
            img = bytearray(open(nuevo, 'rb').read())
        modo = 'disco rearmado'
    else:
        img[BAM + 4] -= 1
        img[BAM + 5] &= 0xFE
        modo = 'sector libre'
    img[0:256] = sector(mensaje, programa)
    open(disco, 'wb').write(img)
    despues = archivos(disco)
    assert [(a, b, c) for a, b, c in antes] == [(a, b, c) for a, b, c in despues], disco
    print(f'{os.path.basename(disco):28} {modo:15} RUN"{programa}"  archivos idénticos: {len(despues)}')


def main():
    carpeta = sys.argv[1]
    for d, (viejo, nuevo) in RENOMBRAR.items():
        ruta = os.path.join(carpeta, d)
        lista = subprocess.run(['c1541', '-attach', ruta, '-list'], capture_output=True, text=True).stdout
        if f'"{viejo}"' in lista:
            subprocess.run(['c1541', '-attach', ruta, '-rename', viejo, nuevo], capture_output=True, check=True)
            print(f'{d:28} {viejo} -> {nuevo}')
    for d, (m, p) in DISCOS.items():
        ruta = os.path.join(carpeta, d)
        if open(ruta, 'rb').read(3) == b'CBM':
            print(f'{d}: ya tiene arranque')
            continue
        poner(ruta, m, p)


if __name__ == '__main__':
    main()
