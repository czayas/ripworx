# RIPworx

El sitio de RIPworx: software para computadoras retro, hecho en Asunción, Paraguay. Se publica con
GitHub Pages en <https://ripworx.dev/> (dominio propio, registrado en Porkbun; la dirección
vieja, `czayas.github.io/ripworx/`, lleva ahí).

Tiene tres juegos: **Pothole Rush** para Commodore 64 (versión 1.0.2, PAL, NTSC y Drean, en disco y
en cartucho EasyFlash), para Commodore 128 (versión 1.0.0, PAL y NTSC, en disco), para MEGA65 (versión 1.0.3) y para ZX Spectrum Next (versión 1.0.0), **Creepin' Crates** para Commodore 128, MEGA65 y ZX Spectrum Next (versión 1.0.0), y **Jumping Jim** para Commodore 64 (versión 1.1.1, PAL, NTSC y Drean; port del juego de roman126 para la ZX
Spectrum Next, con su permiso). Y una herramienta: **RUSH 64**, un shell estilo Unix para Commodore 64
(beta, en disco y cartucho EasyFlash; los paquetes con VICE para Windows y Linux, más adelante).
Y dos demos para Commodore 128: **WORLDMAP** (el mapa del mundo de Seong Je Park, 1.0.0) y
**CALEIDOS** (con CALEIDOS-PETSCII, 0.2.0). El inicio tiene una barra fija con las secciones:
Juegos, Herramientas, Demos y Novedades.

## Qué hay

| Ruta | Qué es |
|---|---|
| `index.html` | El inicio de RIPworx, con la lista de juegos. |
| `potholerush/index.html` | La página de Pothole Rush: la presentación y una tarjeta por máquina (`#descargar`, para que los enlaces viejos sigan andando). Cada port tiene su página propia, con sus capturas (pedido de Carlos, 28/10/2026). |
| `potholerush/img/` | Lo común a todas las máquinas: la tapa, el SEGUI y las fotos de Sebas y Carlos. |
| `potholerush/c64/` | La página de la Commodore 64 y, en `img/`, sus capturas, el video, los sprites. |
| `potholerush/mega65/` | La página de la MEGA65 (con "¿Qué paquete elijo?": qué hace cada paquete, dónde guarda el avance y cómo no dejar rastros) y, en `img/`, sus capturas, el video y los dibujos: los arma `tools/sitio/imagenes_mega65.py` del repositorio del juego (rama `port-mega65`). |
| `potholerush/c128/` | La página de la Commodore 128 (como la de la MEGA65, con una sola descarga: el zip con el disco y los manuales) y, en `img/`, sus capturas, el video y los dibujos: los arma `tools/sitio/imagenes_c128.py` del repositorio del juego (rama `etapa3-vicii`). |
| `potholerush/next/` | La página de la ZX Spectrum Next, como la de la MEGA65, y en `img/` sus capturas, el video y los dibujos: los arma `tools/sitio/imagenes_next.py` del repositorio del juego (rama `port-next`). |
| `jumpingjim/index.html` | La página de Jumping Jim. |
| `rush/index.html` | La presentación de RUSH (qué es, ELIGE TU MÁQUINA). El logo, en `rush/img/rush-logo.svg` (el de las tapas de las guías). |
| `rush/c64/index.html` | La página de RUSH 64: qué trae, qué necesitas (desde la 0.12.0, cartucho + carpeta), descarga (el zip con el cartucho, la carpeta y la Guía del usuario), las guías (las de las aplicaciones y la del programador con su kit, aparte del zip) y la beta. La letra opcional de 80 columnas (Idun, MIT) tiene su crédito al pie. |
| `rush/c64/img/` | Las capturas en inglés y en castellano (`en-*.png`, `es-*.png`) y el video de la tapa (`tapa.webm`, `tapa.mp4`, `tapa-poster.png`). Se hacen con `tools/sitio/imagenes_rush.py --pruebas` del repo czayas/rush (con el cartucho y la carpeta de su rama `pruebas`); las descargas, con `tools/sitio/descargas_rush.sh --pruebas`, y las tapas de las guías (`guia-*.webp`), con `tools/sitio/tapas_guias.py`. |
| `worldmap/index.html`, `worldmap/img/` | La página de WORLDMAP y sus capturas (`tools/sitio/imagenes_worldmap.py` y `descargas_worldmap.sh` de czayas/worldmap). |
| `caleidos/index.html`, `caleidos/img/` | La página de CALEIDOS, sus imágenes y el video de la tapa (`tools/sitio_descargas.sh` de czayas/caleidos). |
| `jumpingjim/img/` | La ilustración de Carlos para la portada (`portada.webp`, `portada-og.jpg`), los ocho niveles, el título, los récords y el video. El logo arcoíris (`logo.png`) y el cielo del nivel 1 (`fondo.png`) quedan guardados, sin usar por ahora. |
| `herramientas/jumpingjim-capturas.py` | Saca de VICE las capturas y el video de Jumping Jim. |
| `descargas/` | Los zip para descargar: el de Pothole Rush (`.d64`, `.prg`, `.crt`, los manuales, un `LEAME-README.txt` y la licencia CC BY-NC-ND 4.0 en `LICENCIA-LICENSE.txt`) y el de Jumping Jim (copia del de `czayas/jumpingjim/releases/`). |
| `estilo.css` | El estilo común, onda Activision clásica: portada de color con el título en Raleway Black y la ilustración, y recuadros de borde grueso como en el manual de Pothole Rush. Cada página tiene su color: violeta Pothole Rush, verde Jumping Jim (el del borde de su ilustración) y azul marino el inicio. |
| `noticias.json` | Las novedades (en los dos idiomas). Después de cambiarlo: `python3 herramientas/noticias.py`, que escribe la sección NOVEDADES del inicio (las últimas 5), `noticias/index.html` (todas) y los canales RSS `noticias.xml` (español) y `news.xml` (inglés). |
| `ver-sitio.py` | Muestra el sitio en la PC: servidor local y una pestaña del navegador (ver abajo). |
| `idioma.js` | Español o inglés: el que eligió el visitante; si no eligió, el de su navegador (español si está en español, si no, inglés). Sin JavaScript se ve en inglés. |
| `fuentes/` | Raleway Black y TeX Gyre Adventor en WOFF2 (licencias en `fuentes/LICENCIAS.md` y `OFL-Raleway.txt`). |
| `img/` | Los logotipos de RIPworx (blanco y violeta), el ícono y las miniaturas de las tarjetas del inicio. |

Los textos están en los dos idiomas en el mismo HTML: cada uno va con `lang="es"` o `lang="en"`
y el CSS muestra solo el elegido.

## Cómo se actualiza

MEGA65: las descargas salen de la rama `lanzamientos` del repositorio del juego con
`tools/sitio/descargas_mega65.sh ../ripworx VERSION` (rama `main`), y las imágenes y el video con
`python3 tools/sitio/imagenes_mega65.py ../ripworx` (rama `port-mega65`).

Commodore 128: el zip con `tools/sitio/zip_c128.sh VERSION` (rama `etapa3-vicii` del repositorio del
juego; deja `build/sitio/PotholeRush-C128-<VERSION>.zip`), que va a `descargas/` con los dos
manuales (`PotholeRush-C128-<VERSION>-Manual-EN.pdf` y `-ES.pdf`, los del zip) y su
`-SHA256SUMS.txt`; las imágenes y el video con `python3 tools/sitio/imagenes_c128.py ../ripworx`
(misma rama).

ZX Spectrum Next: igual, con `tools/sitio/descargas_next.sh ../ripworx VERSION` (rama `main`) y
`python3 tools/sitio/imagenes_next.py ../ripworx` (rama `port-next`).

Commodore 64:

El zip, las capturas y el video se arman desde el repositorio del juego (`czayas/potholerush`), en
la rama `manual` (que trae la rama del juego, `port-etapa6-c64`, con un merge); de ahí salen el
`.d64`, el `.prg` y el `.crt`. `JUEGO=<carpeta>` usa el juego de otro árbol de trabajo:

```bash
tools/sitio/preparar.sh ../ripworx 1.0   # la versión va en el nombre del zip
```

El texto de la página se edita a mano en `potholerush/index.html` (los dos idiomas juntos). Si
cambia la versión, hay que cambiar también el enlace del zip y el texto que dice la versión, y
borrar el zip anterior: en `descargas/` queda solo la última versión de cada programa (decisión
de Carlos, 19/10/2026).

Jumping Jim: el zip se copia tal cual de `releases/` del repositorio `czayas/jumpingjim`, y las
capturas salen de `herramientas/jumpingjim-capturas.py`.

## Novedades

Cada novedad es una entrada de `noticias.json`: fecha, producto (`pr` Pothole Rush, `jj` Jumping
Jim, `rw` RIPworx; da el color y el enlace de la etiqueta), a dónde lleva (`enlace`) y el título y
el texto en español y en inglés. Van solo las que le importan al visitante (versiones nuevas,
máquinas o formatos nuevos, novedades del sitio); los "próximamente", cuando falte poco para una
versión estable (decisiones de Carlos, 21/10/2026). Después: `python3 herramientas/noticias.py`.

Para seguirlas con un lector de RSS (en KDE, Akregator: Feed → Add Feed):
`https://ripworx.dev/noticias.xml` (español) o `https://ripworx.dev/news.xml` (inglés).

## Ver la página en la PC antes de publicar

```bash
cd ripworx
python3 ver-sitio.py          # arranca el servidor y abre el sitio en el navegador
```

`ver-sitio.py` sirve esta carpeta en `http://localhost:8000/` (si el puerto está ocupado, usa
el siguiente libre; se puede elegir otro: `python3 ver-sitio.py 8080`) y abre una pestaña en el
navegador predeterminado. Al presionar cualquier tecla en la consola, cierra el servidor.
Con `--red` también se puede abrir desde otro equipo de la misma red (por ejemplo, un celular
conectado al mismo Wi-Fi): muestra la dirección para escribir en ese navegador. Funciona en
Linux, macOS y Windows, solo con Python 3.

## Publicar

Con una cuenta gratuita de GitHub, Pages solo publica desde repositorios públicos. Cuando la
página esté lista: Settings → General → Change visibility (público) y Settings → Pages → Deploy
from a branch → `main`, carpeta `/ (root)`.

### El dominio ripworx.dev

Registrado en Porkbun (19/10/2026, por tres años). En el DNS de Porkbun: cuatro registros A para
`ripworx.dev` (`185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`), un
CNAME `www` → `czayas.github.io` y el TXT de verificación de GitHub. En GitHub: el dominio
verificado en la cuenta, Settings → Pages → Custom domain `ripworx.dev` (el archivo `CNAME` del
repositorio lo creó GitHub; no hay que borrarlo) y Enforce HTTPS (obligatorio en los .dev).
