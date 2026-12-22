# Introducción {.intro #introduccion}

Felicitaciones por elegir CMD-OS, un entorno de trabajo al estilo del DOS para tu Commodore 128.
CMD-OS (Command-OS) arranca desde un disco en la 1571, usa la pantalla de 80 columnas del chip VDC
y hace andar el procesador a 2 MHz, el doble de lo habitual. Desde su línea de comandos manejas
tus disqueteras con letras, como en una PC de los ochenta: `A:`, `B:`, `C:`, `D:`.

CMD-OS es obra de Oscar Flor, «Crazy Retro Boy», integrante de Retro Informática Paraguay, que lo
creó con la ayuda de Codex, de OpenAI. Esta guía la escribimos en RIPworx para que puedas
aprovecharlo aunque nunca hayas usado una línea de comandos.

Veamos lo que te espera. Además de los comandos para listar, copiar, renombrar, borrar y revisar
archivos, CMD-OS trae cuatro aplicaciones:

- **EDIT**, un editor de textos con menús, para escribir notas, cartas o archivos por lotes.
- **BASIC**, un editor y compilador de un BASIC sencillo, con dos juegos de ejemplo.
- **COMPOSE**, un "tracker" para componer música para el chip de sonido SID.
- **PLAY**, que toca canciones en el formato de SIDPlayer, con las letras para cantar.

Si tienes memoria expandida (una REU, como la Commodore 1750, o una GeoRAM o una NeoRAM),
CMD-OS la usa como una unidad más, `M:`, rápida como un disco RAM, y te deja **suspender** una
aplicación para volver a ella más tarde, como si cambiaras de ventana.

Si solo quieres empezar, el capítulo 1 explica cómo arrancarlo y el capítulo 2 tus primeros
comandos. El resto lo puedes leer a medida que lo necesites. Y si te pierdes, escribe `help`:
CMD-OS trae su propia ayuda, en siete páginas.

¡Bienvenido a una nueva forma de usar tu Commodore 128!

::: nota
Esta guía describe la versión @VERSION@ de CMD-OS, la que muestra el comando `ver`. Las capturas
de pantalla se sacaron en el emulador VICE (x128), con la edición en castellano.
:::

# Para empezar {#empezar}

## Qué necesitas {#necesitas}

- Una **Commodore 128** (o una 128D) en su propio modo, no en el modo 64.
- Un **monitor de 80 columnas** conectado a la salida RGBI, o un adaptador de esa salida a un
  monitor moderno.
- Una **disquetera 1571** como unidad 8, o algo que la emule. CMD-OS viene en una imagen de disco
  D71, el formato de doble cara de la 1571.
- Opcional: más disqueteras (unidades 9, 10 y 11), una **memoria expandida** (REU de 128 KB a
  16 MB, o GeoRAM o NeoRAM de 512 KB a 4 MB) y un segundo chip SID para la música en estéreo.

En una computadora moderna, todo eso lo da el emulador **VICE**, con su programa `x128`.

## Qué trae {#que-trae}

| Archivo | Qué es |
|---|---|
| `cmd-os.d71` | El disco de arranque, en inglés. |
| `cmd-os-es.d71` | El disco de arranque, en castellano. |
| `CMD-OS-Guia-del-usuario-ES.pdf` | Esta guía. |
| `CMD-OS-Users-Guide-EN.pdf` | Esta guía, en inglés. |
| `LICENSE.txt` | La licencia MIT de CMD-OS. |

Cada disco trae un solo idioma: el sistema, sus aplicaciones y la ayuda. Elige el que prefieras.
En los dos vienen dos programas de ejemplo para BASIC, `circuit.bas` y `sky-arc.bas`.

## Arrancar en una Commodore 128 {#arrancar-c128}

1. Con la computadora apagada, conecta el monitor de 80 columnas y deja la 1571 como unidad 8.
2. Pasa la imagen `cmd-os-es.d71` a un disquete de doble cara (por ejemplo con un ZoomFloppy desde
   la PC), o ponla en un dispositivo que emule una 1571.
3. Inserta el disco, hunde la tecla {40/80} (para usar las 80 columnas) y enciende la computadora.

La Commodore 128 encuentra el disco de arranque y carga CMD-OS sola. Mientras carga, verás el logo
de CMD-OS y una barra de colores que avanza.

![CMD-OS cargando](img/es-cargando.png){.pantalla}

::: nota
Deja siempre el disco de arranque en la unidad 8: CMD-OS vuelve a buscar ahí su intérprete de
comandos y sus aplicaciones.
:::

## Arrancar en VICE {#arrancar-vice}

En VICE, el emulador `x128` hace de Commodore 128. Lo más simple es arrancarlo desde la línea de
comandos con todo lo que CMD-OS necesita:

```text
x128 -drive8type 1571 -8 cmd-os-es.d71 -80col
```

`-drive8type 1571` pone una 1571 en la unidad 8, `-8` le inserta el disco y `-80col` muestra la
pantalla del VDC. Si quieres probar la memoria expandida, agrega `-reu -reusize 16384` (una REU
de 16 MB) o `-georam -georamsize 4096` (una GeoRAM de 4 MB).

Desde los menús de VICE es lo mismo: en *Settings → Peripheral devices → Drive* elige la 1571 para
la unidad 8, inserta el disco con *File → Attach disk image → Drive 8*, y reinicia la máquina
desde el menú *Machine → Reset*.

## La pantalla de arranque {#pantalla-arranque}

Cuando termina de cargar, CMD-OS te dice qué encontró: la pantalla de 80 columnas y su memoria de
video, la velocidad del procesador, las disqueteras conectadas y, si la hay, la memoria expandida.

![CMD-OS listo para trabajar](img/es-arranque.png){.pantalla globo="El indicador: CMD-OS espera un comando" globo-x="18%" globo-y="58%"}

La última línea, `CMD-OS A:>`, es el **indicador** (en inglés, *prompt*). Te avisa que CMD-OS
espera un comando y que la unidad activa es `A:`.

# Los primeros comandos {#primeros}

## Escribir un comando {#escribir}

Un comando es una orden para la computadora. Lo escribes al lado del indicador y pulsas
{RETURN}. Prueba con este:

```text
ver
```

`ver` muestra la versión de CMD-OS y la máquina en la que corre: el procesador, la pantalla, la
memoria expandida y la unidad activa.

![El comando ver](img/es-ver.png){.pantalla}

En esta guía los comandos están en minúsculas, como los escribes en la Commodore sin la tecla
{SHIFT}. Si te equivocas, borra con {INST/DEL} y corrige antes de pulsar {RETURN}.

Tres ayudas para la línea de comandos:

- {F3} trae de vuelta el último comando, para corregirlo o repetirlo.
- `cls` borra la pantalla.
- `status` muestra el código con que terminó el último programa (0 si todo salió bien).

## La ayuda {#ayuda}

Escribe `help` o pulsa la tecla {HELP} de la Commodore 128. La ayuda tiene siete páginas: la
consola y las unidades, los archivos, los programas y los archivos por lotes, EDIT, BASIC y
BASRUN, COMPOSE y PLAY, y la memoria expandida.

![La primera página de la ayuda](img/es-help.png){.pantalla}

{RETURN} pasa a la página siguiente y {ESC} te devuelve a la línea de comandos.

## La memoria {#mem}

`mem` muestra cómo usa CMD-OS la memoria de la Commodore 128: el banco 0, donde vive el sistema,
y el banco 1, con 44 KB para las aplicaciones grandes. Tiene dos páginas: {RETURN} pasa a la
siguiente y {ESC} vuelve.

![El mapa de la memoria](img/es-mem.png){.pantalla}

No hace falta entenderlo para usar CMD-OS, pero es útil si quieres saber qué pasa adentro.

## Apagar {#apagar}

Antes de apagar la computadora, guarda tus documentos y escribe:

```text
exit
```

`exit` te avisa cuándo puedes apagar. Si dejaste aplicaciones suspendidas en la memoria
expandida (el capítulo 7 cuenta qué es eso), te las muestra y te pide que confirmes.

# Unidades y archivos {#unidades}

## Las unidades {#letras}

Piensa en cada unidad como en un archivero. CMD-OS les pone una letra:

| Unidad | Qué es |
|---|---|
| `A:` | La unidad 8 del bus serie: el disco de arranque. |
| `B:` | La unidad 9. |
| `C:` | La unidad 10. |
| `D:` | La unidad 11. |
| `M:` | La memoria expandida, si la hay (capítulo 7). |

Para cambiar de unidad activa, escribe su letra y los dos puntos, por ejemplo `b:`. El
indicador cambia a `CMD-OS B:>`. Un punto (`.`) quiere decir "la unidad activa".

## Ver lo que hay en un disco {#dir}

`dir` muestra los archivos de la unidad activa: cuántos bloques ocupa cada uno, su tamaño en KB, su
tipo y su nombre. Al final, lo usado y lo libre.

![El directorio del disco de arranque](img/es-dir.png){.pantalla}

Puedes pedirle el directorio de otra unidad sin cambiar de unidad activa, y elegir qué mostrar:

| Comando | Qué hace |
|---|---|
| `dir b:` | El directorio de `B:`. |
| `dir *.cmd` | Solo los archivos que terminan en `.cmd`. |
| `dir /w` | Solo los nombres, en columnas. |
| `dir /b` | Solo los nombres, uno por renglón. |
| `dir /p` | Hace una pausa en cada pantalla llena. |

## Los nombres de los archivos {#nombres}

Un nombre puede tener hasta 16 caracteres, contando el punto y la extensión. Usa letras, números,
guiones y guiones bajos, y escribe los nombres tal como los muestra `dir`.

Hay tres tipos de archivos: **PRG** (programas), **SEQ** (secuenciales, como los textos) y
**USR**. Las aplicaciones de CMD-OS son PRG con la extensión `.cmd`; los textos de EDIT, SEQ con
la extensión `.txt`.

Los **comodines** sirven para nombrar varios archivos a la vez: `*` reemplaza cualquier cantidad
de caracteres y `?` reemplaza uno solo. `*.txt` son todos los textos; `nota?.txt`, `nota1.txt`,
`nota2.txt` y así.

## Copiar, renombrar y borrar {#copiar}

| Comando | Qué hace |
|---|---|
| `copy b:notas.txt b:copia.txt` | Copia un archivo. |
| `copy *.bas m:` | Copia todos los `.bas` a `M:`, con los mismos nombres. |
| `ren b:copia.txt viejo.txt` | Le cambia el nombre a un archivo, en la misma unidad. |
| `del b:viejo.txt` | Borra un archivo. `erase` hace lo mismo. |
| `del *.bak /p` | Pregunta antes de borrar cada archivo. |

`copy` copia archivos PRG, SEQ y USR, y nunca escribe encima de un archivo que ya existe: si el
destino ya está, elige otro nombre. `del *` y `del *.*` piden confirmación antes de borrarlo todo.

::: nota
Cuida el disco de arranque. Antes de borrar con comodines, usa `dir` con el mismo patrón para ver
qué archivos van a desaparecer. Y no borres `boot`, `kernel`, `shell` ni las aplicaciones.
:::

## Revisar un disco {#chkdsk}

Si sospechas que un disco tiene un problema, `chkdsk` lo revisa y lo repara:

```text
chkdsk a:
```

En las disqueteras, `chkdsk` usa la validación del DOS de la disquetera, que puede descartar
archivos que quedaron abiertos. En `M:` repara las cadenas de bloques y recupera los bloques
perdidos, y te dice cuántos archivos tuvo que acortar. `chkdsk .` revisa la unidad activa.

# EDIT, el editor de textos {#edit}

## Abrir y escribir {#edit-abrir}

EDIT escribe y lee archivos de texto (SEQ) de hasta 31 KB. Para empezar un documento:

```text
edit notas
```

Si `notas.txt` existe, EDIT lo abre; si no, empieza un documento vacío y te propone ese nombre al
guardar. EDIT agrega `.txt` cuando no pones extensión. Con `edit` a secas empiezas un documento
sin nombre.

![Una lista en EDIT](img/es-edit.png){.pantalla}

Arriba está la barra de menús; abajo, el nombre del archivo, si hay cambios sin guardar
(`* Modificado`) y cuántos bytes usas de los que caben.

## Los menús {#edit-menus}

{F7} abre los menús **Archivo**, **Edición** y **Ayuda**. Te mueves con las flechas, eliges con
{RETURN} y cierras con {ESC}. Cada opción muestra su atajo de teclado.

![El menú Edición](img/es-edit-menu.png){.pantalla}

{HELP} (o **Ayuda → Ayuda**) abre una ventana amarilla con las teclas. **Ayuda → Acerca de**
muestra el nombre del programa y su autor.

## Guardar y abrir {#edit-guardar}

{F3} guarda. La primera vez, EDIT te pide el nombre; si el documento ya tiene uno, te lo propone.
{F1} abre otro documento.

![Guardar un documento](img/es-edit-guardar.png){.pantalla}

En las ventanas de abrir y guardar, la unidad aparece antes del nombre: {F2} la cambia. Si pulsas
{RETURN} (o {F1}) con el nombre vacío, ves la lista de los archivos SEQ de esa unidad.

## Las teclas de EDIT {#edit-teclas}

| Teclas | Qué hacen |
|---|---|
| {F1} / {F3} | Abrir / guardar. |
| {F7} | Los menús. |
| {F2} / {F4} | Al principio / al final del documento. |
| {F6} / {F8} | Al principio / al final del renglón. |
| {CTRL} + {U} / {CTRL} + {D} | Una página arriba / abajo. |
| {TAB} | Cuatro espacios. |
| {F5} | Marca el comienzo de una selección. |
| {CTRL} + {C} / {X} / {V} | Copiar / cortar / pegar la selección. |
| {ESC} | Cancela la selección. |

Para copiar un pedazo de texto: pon el cursor al principio, pulsa {F5}, lleva el cursor al final
y pulsa {CTRL} + {C}. Después, en el lugar de destino, {CTRL} + {V}. Caben 512 bytes.

# BASIC, para programar {#basic}

## Un juego de ejemplo {#basic-ejemplo}

BASIC es un editor y un compilador de un BASIC sencillo. El disco trae dos juegos de ejemplo.
Abre el primero:

```text
basic circuit.bas
```

![circuit.bas en el editor de BASIC](img/es-basic.png){.pantalla}

El editor se maneja como EDIT: {F1} abre, {F3} guarda el programa fuente (`.bas`) y {F7} abre
los menús, que aquí suman el menú **Ejecutar**.

![El menú Ejecutar](img/es-basic-menu.png){.pantalla}

## Compilar y correr {#basic-correr}

- **Ejecutar → Compilar** ({CTRL} + {B}) convierte el programa en un archivo `.prg` que corre
  rápido.
- **Ejecutar → Ejecutar** ({CTRL} + {R}) lo compila, lo guarda y lo corre enseguida.

Elige **Ejecutar** y juega: `circuit` es una víbora que junta relés, con {W}, {A}, {S} y {D}.
{ESC} lo detiene; al terminar, {RETURN} o {ESC} te devuelven al editor.

![circuit, compilado y corriendo](img/es-circuit.png){.pantalla}

Si el compilador encuentra un error, te lo dice en una ventana y, al cerrarla, el cursor va al
renglón del problema.

Un programa ya compilado se corre desde la línea de comandos con `basrun circuit.prg`, con
`circuit.prg` o con `circuit` a secas. El otro ejemplo, `sky-arc.bas`, es un juego para dos.

## El lenguaje {#basic-lenguaje}

Un renglón por instrucción, con números de renglón crecientes, del 1 al 65535. Los números son
enteros, de −32768 a 32767.

| Instrucción | Qué hace |
|---|---|
| `A=4`, `LET X(A)=7` | Variables de la A a la Z, y una lista (A() a Z()) con índices del 0 al 127. |
| `+ - * / MOD` | Las cuentas. La división descarta los decimales. |
| `= <> < <= > >=` | Las comparaciones dan 1 (verdadero) o 0 (falso). |
| `IF A>4 THEN 100`, `GOTO 100` | Saltar a un renglón. |
| `GOSUB 100`, `RETURN` | Llamar a una subrutina y volver (hasta 32 llamadas anidadas). |
| `PRINT "Puntos ";A` | Escribir. Un `;` al final deja el cursor en el mismo renglón. |
| `CLS`, `LOCATE 4,10` | Borrar la pantalla; llevar el cursor al renglón 4, columna 10. |
| `K=KEY()` | La tecla pulsada, o 0 si no hay ninguna. |
| `R=RND(10)` | Un número al azar del 0 al 9. |
| `WAIT 5` | Esperar cinco cuadros de video. |
| `REM`, `'`, `END` | Un comentario; el final del programa. |

Un programa fuente puede ocupar hasta 12 KB, con hasta 256 renglones; el compilado, hasta 8 KB.

# COMPOSE y PLAY, la música {#musica}

## La grilla {#grilla}

COMPOSE es un "tracker": en lugar del pentagrama, la música se escribe en una grilla donde el
tiempo corre de arriba hacia abajo. Cada renglón es una semicorchea y cada columna es una voz
del chip SID: `SID1-1`, `SID1-2` y `SID1-3` son las tres del primero, y las otras tres son las de
un segundo SID, si lo tienes.

```text
compose
```

| Figura | Renglones |
|---|---|
| Semicorchea | 1 |
| Corchea | 2 |
| Negra | 4 |
| Blanca | 8 |
| Redonda | 16 |

## Tu primera melodía {#melodia}

Las teclas de abajo del teclado son las notas: {Z} do, {S} do♯, {X} re, {D} re♯, {C} mi, {V} fa,
{G} fa♯, {B} sol, {H} sol♯, {N} la, {J} la♯ y {M} si. {<} y {>} cambian de octava. Después de cada
nota el cursor baja un renglón; para una negra, baja tres más con la flecha.

Así empieza el *Himno a la alegría* de Beethoven, en negras: mi, mi, fa, sol, sol, fa, mi, re…

![El Himno a la alegría en COMPOSE](img/es-compose.png){.pantalla}

Los `...` sostienen la nota anterior de esa voz. {ESPACIO} la corta (`===`) e {INST/DEL} borra lo
que hay en la celda. {F5} toca la canción desde el principio; {ESC} la detiene.

## Los menús de COMPOSE {#compose-menus}

{F7} abre los menús **Archivo**, **Canción** y **Ayuda**.

![El menú Canción](img/es-compose-menu.png){.pantalla}

En **Canción** están, entre otras cosas, el **orden** de los patrones (cada patrón tiene 32
renglones, dos compases de 4/4), la **forma de onda** de cada voz (triángulo, diente de sierra,
pulso o ruido), la salida del segundo SID, los **subtítulos** para cantar, y los atajos para
alargar ({CTRL} + {I}) o acortar ({CTRL} + {K}) una nota. {+} y {−} cambian el tempo.

{F3} guarda la canción en el formato de SIDPlayer, el de los programas de música de la Commodore
de los ochenta: un archivo `.mus` con las voces del primer SID, un `.str` con las del segundo y,
si hay letra, un `.wds`.

![Guardar la canción](img/es-compose-guardar.png){.pantalla}

## PLAY {#play}

PLAY toca canciones de SIDPlayer desde la línea de comandos, con una barra por voz que se mueve
con la música y la letra, si la tiene:

```text
play oda
```

![PLAY tocando el Himno a la alegría](img/es-play.png){.pantalla}

Para usar el segundo SID, agrega su dirección: `play oda d420`. {ESC} o {RUN/STOP} detienen la
música.

# La memoria expandida {#memoria}

## La unidad M: {#unidad-m}

Si tu Commodore 128 tiene una REU (de 128 KB a 16 MB) o una GeoRAM o NeoRAM, CMD-OS la detecta al
arrancar y la usa como una unidad más, `M:`. La primera vez hay que darle formato:

```text
format m:
```

CMD-OS pregunta antes de borrar nada: pulsa {S} para seguir (en la edición en inglés, {Y}).

![Formato de la memoria expandida](img/es-format.png){.pantalla}

Desde ahí, `M:` se usa como cualquier disco, pero mucho más rápido: `m:` la elige, `dir` muestra
lo que tiene y `copy` lleva archivos de un lado al otro.

![Archivos en M:](img/es-dir-m.png){.pantalla}

::: nota
Lo que está en `M:` se pierde al apagar, salvo que tu cartucho (o VICE) conserve la memoria.
Antes de apagar, copia a un disco lo que quieras guardar.
:::

## Suspender y volver {#sesiones}

Con `M:` lista, puedes dejar una aplicación abierta, volver a la línea de comandos y retomarla
después donde la dejaste. Desde EDIT, COMPOSE o la línea de comandos, pulsa {ALT} + {TAB} (en
VICE, si tu computadora se queda con esa combinación, usa {CTRL} + {Y}).

![Cambiar de sesión](img/es-sesion.png){.pantalla}

Elige **Shell** para suspender la aplicación y volver a la línea de comandos, o una sesión
suspendida para retomarla. Cada sesión lleva el nombre de su aplicación y un número, como `edit0`
o `compose0`. **Descartar** borra una sesión, después de preguntarte.

Una sesión guarda el estado de la aplicación, no tu documento: guarda también el archivo.

# Programas y archivos por lotes {#programas}

## Correr programas {#run}

Para correr una aplicación de CMD-OS o un programa compilado con BASIC, basta su nombre. CMD-OS
busca primero un `.bat`, después un `.cmd` y por último un `.prg`. `run` hace lo mismo, y sirve
para programas de otra unidad: `run b:juego.prg`. Con `a:compose` usas una aplicación del disco
de arranque mientras la unidad activa sigue siendo otra.

## Los programas de siempre {#run128}

Los programas comunes de la Commodore salen de CMD-OS y corren solos:

| Comando | Qué hace |
|---|---|
| `run128 b:programa.prg` | Corre un programa de la Commodore 128, con el BASIC 7.0. |
| `run64 b:juego.prg` | Pasa al modo 64 y corre un programa de la Commodore 64. |

Si el nombre tiene espacios, va entre comillas: `run64 b:"mi juego.prg"`. Para `run64`, usa la
salida de 40 columnas. Para volver a CMD-OS, reinicia la máquina en modo 128 con el disco de
arranque puesto.

## Archivos por lotes {#lotes}

Un archivo por lotes es una lista de comandos que CMD-OS ejecuta uno tras otro. Lo escribes con
EDIT y lo guardas con la extensión `.bat`:

```text
@echo off
rem Mi primer archivo por lotes
echo Listado de programas
dir *.cmd /w
pause
```

Guárdalo como `list.bat` y córrelo con `list` o con `run list.bat`.

![Un archivo por lotes en marcha](img/es-bat.png){.pantalla}

| Instrucción | Qué hace |
|---|---|
| `echo texto` | Escribe el texto. `@echo off` deja de mostrar los comandos. |
| `rem` | Un comentario. |
| `pause` | Espera una tecla. |
| `%1` … `%9` | Los argumentos: con `run buscar.bat *.txt`, `%1` es `*.txt`. |
| `shift` | Corre los argumentos un lugar. |
| `call otro.bat` | Corre otro archivo por lotes y vuelve. |
| `goto fin` | Salta al renglón que empieza con `:fin`. |
| `if exist archivo …` | Hace algo si el archivo existe (`if not exist`, si no). |
| `if errorlevel 1 …` | Hace algo si el último programa terminó con un código de 1 o más. |

Cada renglón puede tener hasta 79 caracteres, y puede haber hasta tres archivos por lotes
activos a la vez.

# Apéndices {.apendices #apendices}

## A. Todos los comandos {#apendice-comandos}

| Comando | Qué hace |
|---|---|
| `a:` … `d:`, `m:` | Elige la unidad activa. |
| `dir [unidad:][patrón] [/b] [/w] [/p]` | Lista los archivos. |
| `copy origen [destino]` | Copia archivos PRG, SEQ y USR. |
| `ren origen destino` | Cambia el nombre de archivos en la misma unidad. |
| `del [unidad:]patrón [/p]`, `erase` | Borra archivos. |
| `chkdsk unidad:` | Revisa y repara un disco o `M:`. |
| `format m: [/f]` | Da formato a la memoria expandida (`/f`: aunque esté en uso). |
| `run [unidad:]nombre [argumentos]` | Corre un programa o un archivo por lotes. |
| `run128`, `run64` | Corre un programa común de la C128 o de la C64. |
| `edit [archivo]` | El editor de textos. |
| `basic [archivo.bas]`, `basrun programa.prg` | El editor y compilador de BASIC; correr lo compilado. |
| `compose [canción]`, `play canción [sid]` | Componer y tocar música. |
| `ver`, `mem`, `status` | La versión, la memoria y el último código de salida. |
| `cls` | Borra la pantalla. |
| `help` | La ayuda. |
| `exit` | Prepara la máquina para apagarla. |

## B. Si algo no anda {#apendice-problemas}

| Problema | Qué revisar |
|---|---|
| No aparece el indicador. | El modo 128, la salida de 80 columnas y el disco de arranque en la unidad 8, que debe ser una 1571. |
| No encuentra un archivo. | La unidad, el nombre, la extensión y el tipo. Míralo con `dir`. |
| `M:` no está. | Que la memoria expandida esté conectada (y activada en VICE), detectada al arrancar y con formato. |
| `run64` deja la pantalla negra. | Pasa a la salida de 40 columnas. |

## C. Algunas palabras {#apendice-glosario}

| Palabra | Qué quiere decir |
|---|---|
| **IEC** | El bus serie de la Commodore, al que se conectan las disqueteras. |
| **VDC** | El chip de la pantalla de 80 columnas de la Commodore 128. |
| **SID** | El chip de sonido de la Commodore. |
| **REU** | Una expansión de memoria (RAM Expansion Unit), como la Commodore 1750. |
| **PRG**, **SEQ** | Archivo de programa; archivo secuencial (de texto, por ejemplo). |
| **CMDP** | El formato de las aplicaciones de CMD-OS (los `.cmd`). |

## D. Sobre CMD-OS {#apendice-creditos}

CMD-OS fue creado por **Oscar Flor** («Crazy Retro Boy»), de Retro Informática Paraguay, con la
ayuda de **Codex**, de OpenAI. Es software libre, con licencia MIT: su código fuente, con una
guía para quienes quieran escribir aplicaciones para CMD-OS, está en
github.com/odflor/cmdos.

Esta guía la escribió RIPworx con la ayuda de **Claude**, de Anthropic, a partir de la
documentación de Oscar y de pruebas en el emulador VICE.
