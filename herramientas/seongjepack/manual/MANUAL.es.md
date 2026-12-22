<!--
  Seong Je Pack: manual de instrucciones (español neutro, con tuteo). MANUAL.en.md es su traducción:
  cualquier cambio de contenido va en los dos. Fuente del PDF: herramientas/seongjepack/armar.py.
  Los textos que los juegos muestran en pantalla quedan como en el juego.
-->

<div class="tapa" markdown="1">

<div class="tapa-cabeza">
<p class="tapa-titulo">SEONG JE PACK</p>
<p class="tapa-sub">INSTRUCCIONES · COMMODORE 128</p></div>

![Los juegos del Seong Je Pack](img/portada.png){: .tapa-ilus }

<p class="tapa-texto">Naves de vectores verdes, cavernas de lava, un astronauta sin oxígeno, un
submarino solo contra la flota, un ajedrez que conoce los campeonatos del mundo de casi siglo y
medio… y un caleidoscopio para descansar la vista. Nueve programas para la Commodore 128 hechos
por Seong Je Park en 2026, casi todos en las 80 columnas de su chip VDC. Lee estas páginas antes
de despegar.</p>

![RIPWORX](img/ripworx.png){: .tapa-logo }

</div>

<div class="caja" markdown="1">

## LO BÁSICO DEL PACK

1. **La máquina.** Todos los programas son para la **Commodore 128 en su propio modo** (no en
   modo 64). Necesitas una disquetera (1541, 1571 o 1581) o una SD2IEC, una Ultimate o un
   emulador.
2. **La pantalla.** Seis programas usan la **pantalla de 80 columnas** (el chip VDC): conecta el
   monitor a la salida RGBI (o usa un adaptador para un monitor moderno) y, para Kaleido80 Solar,
   enciende la computadora con la tecla **40/80** hundida. Los otros tres usan la **pantalla de
   40 columnas** de siempre. Cada juego te lo dice en su recuadro, y la tabla de abajo también.
3. **Los controles.** Un **joystick en el puerto 2** sirve en todos los juegos de acción, y el
   teclado también: cada juego trae varias combinaciones (W A S D, I J K L o los cursores).
4. **Cargar un juego.** Todos los discos arrancan solos: inserta el disco y enciende la
   computadora (o escribe `BOOT` y pulsa RETURN). También puedes cargarlos con `RUN"nombre"`, con
   el nombre de la tabla.
5. **En VICE.** Usa **x128**, inserta el disco en la unidad 8 (*File → Attach disk image*) y
   reinicia la máquina; o arrástralo a la ventana. Los juegos de 80 columnas se ven en la ventana
   del VDC. Desde la línea de comandos: `x128 -80col -8 asalto-vectorial.d64`.

| Disco | Programa | Pantalla | Cargar con |
|---|---|---|---|
| `asalto-vectorial.d64` | Asalto Vectorial | 80 columnas | arranca solo (`BOOT`), o `RUN"asalto vectorial"` |
| `astronaut.d64` | Astronaut | 80 columnas | arranca solo (`BOOT`), o `RUN"astronaut"` |
| `cavernaut.d64` | Cavernaut | 80 columnas | arranca solo (`BOOT`), o `RUN"cavernaut"` |
| `galaxia.d64` | Galaxia | 80 columnas | arranca solo (`BOOT`), o `RUN"galaxia"` |
| `space-attack-ii.d64` | Space Attack II | 40 columnas | arranca solo (`BOOT`), o `RUN"space attack ii"` |
| `star-rift.d64` | Star Rift | 40 columnas | arranca solo (`BOOT`), o `RUN"star rift"` |
| `u-boat.d64` | U-Boat | 40 columnas | arranca solo (`BOOT`), o `RUN"uboat"` |
| `chess-80.d64` / `.d81` | Chess 80 Column | 80 columnas | arranca solo (`BOOT`) |
| `chess-40.d64` / `.d81` | Chess 40 Column | 40 columnas | arranca solo (`BOOT`) |
| `extra-kaleido80-solar.d64` | Kaleido80 Solar (extra) | 80 columnas | arranca solo (`BOOT`), o `RUN"kaleido80 solar"` |

En casi todos los juegos de acción, **1, 2 y 3** cambian el color del "fósforo" de la pantalla
(verde, rojo o ámbar, como los monitores de antes) y el **récord** queda guardado mientras no
apagues la computadora.

</div>

<div class="caja" markdown="1">

## ASALTO VECTORIAL

![Asalto Vectorial: la pantalla de título](img/asalto-titulo.png){: .pantalla-derecha }

*Vector Assault 128 · versión 6 · 80 columnas*

Tu nave vuela hacia la derecha sobre un paisaje de líneas verdes, entre montañas y cavernas.
**La misión:** llegar a la base enemiga y bombardearla. Cada base destruida vale **1000 puntos
por el número del nivel**, y la barra BASE de arriba te muestra cuánto falta.

En el camino te esperan cazas (FIGHTER, 100 puntos), platillos (SAUCER, 150), naves erráticas
(ERRATIC, 200), torretas (TURRET, 100) y misiles (MISSILE, 50 u 80). El disparo lanza a la vez
el láser hacia adelante y una bomba hacia abajo.

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Mover la nave | Palanca | W S A D, I K J L o los cursores |
| Láser y bomba | Disparo | Espacio |
| Volver al menú | | RUN/STOP |
| Color del monitor | | 1 verde, 2 rojo, 3 ámbar |

![Asalto Vectorial en vuelo](img/asalto-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## ASTRONAUT

![Astronaut: la pantalla de título](img/astronaut-titulo.png){: .pantalla-derecha }

*Versión 5 · 80 columnas*

Una nave alienígena abandonada flota en el espacio y tú entras a buscar su **fuente de
energía**, escondida detrás de una de las puertas. Tienes que encontrarla y salir **antes de
que se te acabe el oxígeno** (la barra de arriba). Cuidado con los rayos, los robots, los pozos y
las paredes que aplastan.

Recorres la nave por sus pisos y escaleras: arriba de la pantalla ves el tiempo (SEC), tus vidas
(LIVES) y el puntaje. Al empezar eliges la dificultad, de 1 a 3 (de BEGINNER en adelante).

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Moverse, subir y bajar | Palanca | W A S D |
| Saltar | Disparo | Espacio |
| Abrir una puerta | Palanca arriba | W |
| Color de la pantalla | | F1 a F7 |
| Salir | | Q |

![Astronaut: la nave abandonada](img/astronaut-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## CAVERNAUT

![Cavernaut: la pantalla de título](img/cavernaut-titulo.png){: .pantalla-derecha }

*Un rescate en las cavernas · versión 4 · 80 columnas*

Tu cohete baja por cavernas profundas para **rescatar el tesoro**. Con el motor principal
subes; con los laterales te corres a los costados. **Aterriza suave** y **no toques la lava**.
Las plataformas marcadas con **F** recargan el combustible (la barra FUEL). Una vez en el suelo,
puedes soltar **dinamita** para abrirte paso.

Abajo de la pantalla ves el nivel (LEVEL), las vidas (LIVES), la dinamita que te queda
(DYNAMITE), el puntaje (SCORE) y el combustible.

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Motor principal (subir) | Disparo | Espacio |
| Motores laterales | Palanca a los lados | Cursores, A D o J L |
| Soltar dinamita (aterrizado) | Palanca abajo | S, K o cursor abajo |
| Elegir el nivel | | F1 |
| Color | | C, o 1 verde, 2 ámbar, 3 rojo |
| Menú / salir | | RUN/STOP / Q |

![Cavernaut, bajando por la caverna](img/cavernaut-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## GALAXIA

![Galaxia: la pantalla de título](img/galaxia-titulo.png){: .pantalla-derecha }

*Galaxia 128D · 80 columnas, fósforo verde*

La flota invasora forma en lo alto de la pantalla y, de a uno o de a varios, sus naves se lanzan
en picada sobre tu cañón. Derríbalas antes de que te toquen.

| Enemigo | En formación | En picada |
|---|---|---|
| Nave grande | 150 | 300 |
| Nave chica | 50 | 100 |
| Nave madre (desde la etapa 3) | 10 por cada impacto | 2000 al destruirla |

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Izquierda | Palanca | A, J o cursor izquierda |
| Derecha | Palanca | D, L o cursor derecha |
| Disparar | Disparo | Espacio |
| Empezar / salir | | Espacio / RUN/STOP |

![Galaxia: la flota en formación](img/galaxia-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## SPACE ATTACK II

![Space Attack II: la pantalla de título](img/spaceattack-titulo.png){: .pantalla-derecha }

*Vertical Assault 128 · versión 24 · 40 columnas*

Un juego de naves de arriba hacia abajo: tu nave avanza por un cañadón y tiene que **llegar a
la base antes de que se acabe el combustible**. Hacia arriba aceleras, hacia abajo frenas.

Puntos: crucero (CRUISER) 100, platillo (SAUCER) 150, sputnik 200, marciano (MARTIAN) 300,
torreta (TURRET) 100 y misil (MISSILE) 50. En la pantalla de título eliges con la palanca la
destreza (SKILL), la nave (SHIP) y el color.

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Acelerar / frenar | Palanca arriba / abajo | Cursores |
| Mover la nave | Palanca a los lados | Cursores |
| Disparar | Disparo | Espacio |
| Color | | 1, 2 y 3 |
| Música | | M |

![Space Attack II: por el cañadón](img/spaceattack-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## STAR RIFT

![Star Rift: la pantalla de título](img/starrift-titulo.png){: .pantalla-derecha }

*Vertical Assault C128 · versión 3 · 40 columnas*

El hermano de Space Attack II: otra vez de arriba hacia abajo, por una grieta entre las
estrellas, contra cruceros cohete (100), platillos (150), sputniks (200), máquinas de guerra
marcianas (300), misiles (50) y torretas (100).

Antes de empezar eliges la dificultad (**6** BEGINNER, **7** AMATEUR, **8** EXPERT, **9** ACE),
la nave (**4** caza, **5** redonda) y el color (**1** verde, **2** rojo, **3** ámbar).

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Acelerar / frenar | Palanca arriba / abajo | Cursores, W S o I K |
| Mover la nave | Palanca a los lados | Cursores, A D o J L |
| Disparar | Disparo | Espacio |

![Star Rift: nivel 1](img/starrift-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## U-BOAT

![U-Boat: la pantalla de título](img/uboat-titulo.png){: .pantalla-derecha }

*40 columnas · en castellano*

Un submarino solo en el mar. Avanza esquivando el fondo y los peligros, y hunde lo que se te
cruce con tus **torpedos**. Arriba de la pantalla ves los puntos (PTS), las vidas (VIDAS), el
nivel (NIVEL) y la distancia recorrida (DIST).

| Acción | Joystick (puerto 2) | Teclado |
|---|---|---|
| Mover | Palanca | Cursores, o Q A (arriba y abajo) y O P (izquierda y derecha) |
| Torpedo | Disparo | Espacio |
| Zarpar | Disparo | Espacio |
| Color | | 1 verde, 2 rojo, 3 azul |

![U-Boat, en la superficie](img/uboat-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## CHESS: EL AJEDREZ

![Chess 80 Column: la pantalla de título](img/chess80-titulo.png){: .pantalla-derecha }

*Chess 80 Column y Chess 40 Column · en castellano y en inglés*

Un ajedrez completo en código de máquina, en dos versiones: **Chess 80 Column** para la pantalla
de 80 columnas y **Chess 40 Column** para la de 40. Cada una viene en dos discos: el **D64**, con
las partidas históricas hasta 1950, y el **D81** (para la 1581), con **1051 partidas**, el
manual (`leeme` y `readme`) y el código fuente del programa. La música de la presentación es
*Für Elise*, de Beethoven, en un arreglo propio.

Al arrancar eliges el idioma (**1** español, **2** inglés), después el modo:

1. Juegas con las blancas.
2. Juegas con las negras.
3. Dos jugadores.
4. Demostración: la computadora contra la computadora.
5. Partidas históricas.

…y el nivel, del **1 al 8**: principiante, novato, aficionado, club (5 segundos por jugada),
club fuerte (15 s), experto (30 s), torneo (1 minuto) y análisis (3 minutos).

**Las jugadas.** Escribe la casilla de origen y la de destino, por ejemplo `e2e4`, y pulsa
RETURN. Para **coronar**, agrega la pieza: en español `e7e8d` (dama), `t` (torre), `a` (alfil) o
`c` (caballo); en inglés `q`, `r`, `b` o `n`. Para **enrocar**, mueve el rey dos casillas, por
ejemplo `e1g1`.

![Chess 80 Column: la computadora juega contra sí misma](img/chess80-juego.png){: .pantalla }

**Las teclas** (una letra y RETURN; en inglés, entre paréntesis las que cambian):

| Tecla | Qué hace |
|---|---|
| U | Deshace la última jugada |
| N | Partida nueva |
| M | La computadora juega ya (o toma tu bando) |
| P (H) | Una pista |
| V | Da vuelta el tablero |
| C | Los colores del tablero |
| S | El sonido, sí o no |
| G / L | Guarda o carga la partida (lugares 1 a 3) |
| Q | Sale |

Mientras la computadora piensa, cualquier tecla la hace jugar en el acto.

**Las partidas históricas.** Las de los campeonatos del mundo desde 1886, el torneo de candidatos
de 1950 y, en el D81, hasta 2024, el mundial femenino de 1950 y partidas del propio Seong Je.
Con el cursor arriba y abajo y RETURN eliges una; con el cursor a la derecha y a la izquierda la
recorres jugada por jugada. Y con **J** sigues jugando contra la computadora desde esa posición.

![Las partidas históricas](img/chess80-historicas.png){: .pantalla }

**Cómo piensa.** Busca con alfa-beta y profundización iterativa, con tabla de transposición,
jugada nula y otras técnicas de los programas de ajedrez modernos. Mira el material, la
estructura de peones, la pareja de alfiles, las torres en columnas abiertas y el refugio del
rey, y abre con un libro de 178 líneas sacadas de los campeonatos del mundo.

![Chess 40 Column, en la pantalla de 40 columnas](img/chess40-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## EXTRA: KALEIDO80 SOLAR

![Kaleido80 Solar en marcha](img/kaleido-juego.png){: .pantalla-derecha }

*80 columnas · en castellano*

No es un juego: es un **caleidoscopio a pantalla completa** para mirar un rato. Dibuja figuras
que se abren desde el centro con los colores que elijas. Para usarlo, enciende la Commodore 128
con la tecla **40/80** hundida (si no, te pide que lo hagas) y pulsa RETURN en su pantalla de
presentación.

| Teclas | Qué eligen |
|---|---|
| 1 a 9 y 0 | La forma: círculo, cuadrado, rombo, hexágono, octágono, cruz, elipses, estrella o rectángulo |
| Q a P | Los colores, del centro hacia afuera (diez combinaciones) |
| Z a M | El carácter con que dibuja; la coma, una mezcla (lo de fábrica) |
| A a J | La velocidad, de muy lenta a máxima (lo de fábrica) |

Cualquier otra tecla, o RUN/STOP, sale. Cada cambio se anuncia tres segundos en una línea roja.

</div>

<div class="salto"></div>

<div class="contratapa" markdown="1">

<p class="creditos">Todos los programas del Seong Je Pack fueron creados por <b>Seong Je Park</b>,
de Retro Informática Paraguay, en 2026.<br>
Hechos posibles con <b>Claude</b>, de Anthropic.<br>
Publicados por <b>RIPworx</b>.</p>

<p class="creditos">Busca más juegos para la Commodore 128, como <i>Creepin' Crates</i> y
<i>Pothole Rush</i>, en <b>ripworx.dev</b>.</p>

![RIPWORX](img/ripworx.png){: .contratapa-logo }

<p class="version">Manual del Seong Je Pack 1.0 · diciembre de 2026</p>

<p class="contratapa-legal">Puedes copiar y compartir el pack y este manual, gratis y sin fines
comerciales, tal cual y diciendo quién es su autor: licencia Creative Commons BY-NC-ND 4.0
(creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Commodore 128 es una marca registrada de su
respectivo dueño.</p>

<p class="contratapa-pie"><span>© 2026 Seong Je Park</span><span>Hecho en Paraguay</span></p>

</div>
