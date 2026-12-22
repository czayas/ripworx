<!--
  Seong Je Pack: instruction manual (English). Translation of MANUAL.es.md:
  any content change goes in both. PDF source: herramientas/seongjepack/armar.py.
  On-screen texts stay as they appear in the games.
-->

<div class="tapa" markdown="1">

<div class="tapa-cabeza">
<p class="tapa-titulo">SEONG JE PACK</p>
<p class="tapa-sub">INSTRUCTIONS · COMMODORE 128</p></div>

![The Seong Je Pack games](img/portada.png){: .tapa-ilus }

<p class="tapa-texto">Green vector ships, lava caverns, an astronaut running out of oxygen, a
lone submarine against the fleet, a chess game that knows almost a century and a half of world
championships… and a kaleidoscope to rest your eyes. Nine programs for the Commodore 128 made by
Seong Je Park in 2026, most of them on the 80-column screen of its VDC chip. Read these pages
before lift-off.</p>

![RIPWORX](img/ripworx.png){: .tapa-logo }

</div>

<div class="caja" markdown="1">

## PACK BASICS

1. **The machine.** All programs are for the **Commodore 128 in its native mode** (not in 64
   mode). You need a disk drive (1541, 1571 or 1581) or an SD2IEC, an Ultimate or an emulator.
2. **The screen.** Six programs use the **80-column screen** (the VDC chip): connect the monitor
   to the RGBI output (or use an adapter for a modern monitor) and, for Kaleido80 Solar, power
   the computer on with the **40/80** key down. The other three use the usual **40-column
   screen**. Each game says so in its box, and so does the table below.
3. **Controls.** A **joystick in port 2** works in every action game, and so does the keyboard:
   each game offers several layouts (W A S D, I J K L or the cursor keys).
4. **Loading a game.** Every disk starts by itself: insert the disk and power on the computer
   (or type `BOOT` and press RETURN). You can also load them with `RUN"name"`, using the name in
   the table.
5. **In VICE.** Use **x128**, attach the disk to drive 8 (*File → Attach disk image*) and reset
   the machine; or drop it on the window. The 80-column games show in the VDC window. From the
   command line: `x128 -80col -8 asalto-vectorial.d64`.

| Disk | Program | Screen | Load with |
|---|---|---|---|
| `asalto-vectorial.d64` | Vector Assault | 80 columns | starts by itself (`BOOT`), or `RUN"asalto vectorial"` |
| `astronaut.d64` | Astronaut | 80 columns | starts by itself (`BOOT`), or `RUN"astronaut"` |
| `cavernaut.d64` | Cavernaut | 80 columns | starts by itself (`BOOT`), or `RUN"cavernaut"` |
| `galaxia.d64` | Galaxia | 80 columns | starts by itself (`BOOT`), or `RUN"galaxia"` |
| `space-attack-ii.d64` | Space Attack II | 40 columns | starts by itself (`BOOT`), or `RUN"space attack ii"` |
| `star-rift.d64` | Star Rift | 40 columns | starts by itself (`BOOT`), or `RUN"star rift"` |
| `u-boat.d64` | U-Boat | 40 columns | starts by itself (`BOOT`), or `RUN"uboat"` |
| `chess-80.d64` / `.d81` | Chess 80 Column | 80 columns | starts by itself (`BOOT`) |
| `chess-40.d64` / `.d81` | Chess 40 Column | 40 columns | starts by itself (`BOOT`) |
| `extra-kaleido80-solar.d64` | Kaleido80 Solar (extra) | 80 columns | starts by itself (`BOOT`), or `RUN"kaleido80 solar"` |

In almost every action game, **1, 2 and 3** change the colour of the screen "phosphor" (green,
red or amber, like the monitors of old), and the **high score** is kept until you switch the
computer off.

</div>

<div class="caja" markdown="1">

## VECTOR ASSAULT

![Vector Assault: the title screen](img/asalto-titulo.png){: .pantalla-derecha }

*Asalto · Vector Assault 128 · version 6 · 80 columns*

Your ship flies to the right over a landscape of green lines, between mountains and caverns.
**The mission:** reach the enemy base and bomb it. Each base destroyed is worth **1000 points
times the level number**, and the BASE bar at the top shows how far you still have to go.

On the way you meet fighters (FIGHTER, 100 points), saucers (SAUCER, 150), erratic ships
(ERRATIC, 200), turrets (TURRET, 100) and missiles (MISSILE, 50 or 80). The fire button shoots
the laser forward and drops a bomb at the same time.

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Move the ship | Stick | W S A D, I K J L or cursor keys |
| Laser and bomb | Fire | Space |
| Back to the menu | | RUN/STOP |
| Monitor colour | | 1 green, 2 red, 3 amber |

![Vector Assault in flight](img/asalto-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## ASTRONAUT

![Astronaut: the title screen](img/astronaut-titulo.png){: .pantalla-derecha }

*Version 5 · 80 columns*

A derelict alien ship drifts in space and you go in to find its **power source**, hidden behind
one of the doors. Find it and get out **before your oxygen runs out** (the bar at the top).
Beware of rays, robots, pits and crushing walls.

You move through the ship along its floors and ladders: at the top of the screen you see the
time (SEC), your lives (LIVES) and the score. Before starting you choose the difficulty, from 1
to 3 (BEGINNER and up).

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Walk, climb up and down | Stick | W A S D |
| Jump | Fire | Space |
| Open a door | Stick up | W |
| Screen colour | | F1 to F7 |
| Quit | | Q |

![Astronaut: the derelict ship](img/astronaut-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## CAVERNAUT

![Cavernaut: the title screen](img/cavernaut-titulo.png){: .pantalla-derecha }

*A cave rescue · version 4 · 80 columns*

Your rocket goes down into deep caverns to **rescue the treasure**. The main thruster takes you
up; the side thrusters push you sideways. **Land softly** and **don't touch the lava**. Pads
marked **F** refuel you (the FUEL bar). Once on the ground you can drop **dynamite** to clear
the way.

At the bottom of the screen you see the level (LEVEL), lives (LIVES), dynamite left (DYNAMITE),
score (SCORE) and fuel.

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Main thruster (up) | Fire | Space |
| Side thrusters | Stick sideways | Cursor keys, A D or J L |
| Drop dynamite (landed) | Stick down | S, K or cursor down |
| Choose the level | | F1 |
| Colour | | C, or 1 green, 2 amber, 3 red |
| Menu / quit | | RUN/STOP / Q |

![Cavernaut, going down the cavern](img/cavernaut-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## GALAXIA

![Galaxia: the title screen](img/galaxia-titulo.png){: .pantalla-derecha }

*Galaxia 128D · 80 columns, green phosphor*

The invading fleet lines up at the top of the screen and, one by one or in groups, its ships
dive at your cannon. Shoot them down before they hit you.

| Enemy | In formation | Diving |
|---|---|---|
| Large ship | 150 | 300 |
| Small ship | 50 | 100 |
| Mothership (from stage 3) | 10 per hit | 2000 when destroyed |

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Left | Stick | A, J or cursor left |
| Right | Stick | D, L or cursor right |
| Fire | Fire | Space |
| Start / quit | | Space / RUN/STOP |

![Galaxia: the fleet in formation](img/galaxia-juego.png){: .pantalla }

</div>

<div class="caja" markdown="1">

## SPACE ATTACK II

![Space Attack II: the title screen](img/spaceattack-titulo.png){: .pantalla-derecha }

*Vertical Assault 128 · version 24 · 40 columns*

A top-down shooter: your ship flies up a canyon and has to **reach the base before the fuel runs
out**. Push up to speed up, down to slow down.

Points: cruiser (CRUISER) 100, saucer (SAUCER) 150, sputnik 200, martian (MARTIAN) 300, turret
(TURRET) 100 and missile (MISSILE) 50. On the title screen you choose the skill (SKILL), the
ship (SHIP) and the colour with the stick.

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Speed up / slow down | Stick up / down | Cursor keys |
| Move the ship | Stick sideways | Cursor keys |
| Fire | Fire | Space |
| Colour | | 1, 2 and 3 |
| Music | | M |

![Space Attack II: up the canyon](img/spaceattack-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## STAR RIFT

![Star Rift: the title screen](img/starrift-titulo.png){: .pantalla-derecha }

*Vertical Assault C128 · version 3 · 40 columns*

Space Attack II's sibling: top-down again, along a rift between the stars, against rocket
cruisers (100), flying saucers (150), sputniks (200), martian war machines (300), missiles (50)
and turrets (100).

Before starting you choose the difficulty (**6** BEGINNER, **7** AMATEUR, **8** EXPERT, **9**
ACE), the ship (**4** fighter, **5** round) and the colour (**1** green, **2** red, **3** amber).

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Speed up / slow down | Stick up / down | Cursor keys, W S or I K |
| Move the ship | Stick sideways | Cursor keys, A D or J L |
| Fire | Fire | Space |

![Star Rift: level 1](img/starrift-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## U-BOAT

![U-Boat: the title screen](img/uboat-titulo.png){: .pantalla-derecha }

*40 columns · on-screen texts in Spanish*

A lone submarine at sea. Move ahead dodging the seabed and the dangers, and sink whatever
crosses your path with your **torpedoes**. At the top of the screen you see the points (PTS),
lives (VIDAS), level (NIVEL) and distance travelled (DIST).

| Action | Joystick (port 2) | Keyboard |
|---|---|---|
| Move | Stick | Cursor keys, or Q A (up and down) and O P (left and right) |
| Torpedo | Fire | Space |
| Set sail | Fire | Space |
| Colour | | 1 green, 2 red, 3 blue |

![U-Boat, on the surface](img/uboat-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## CHESS

![Chess 80 Column: the title screen](img/chess80-titulo.png){: .pantalla-derecha }

*Chess 80 Column and Chess 40 Column · in English and Spanish*

A complete chess program in machine code, in two versions: **Chess 80 Column** for the
80-column screen and **Chess 40 Column** for the 40-column one. Each comes on two disks: the
**D64**, with the historical games up to 1950, and the **D81** (for the 1581), with **1051
games**, the manual (`readme` and `leeme`) and the program's source code. The intro music is
Beethoven's *Für Elise*, in Seong Je's own arrangement.

At start-up you choose the language (**1** Spanish, **2** English), then the mode:

1. You play White.
2. You play Black.
3. Two players.
4. Demo: the computer against itself.
5. Historical games.

…and the level, from **1 to 8**: beginner, novice, casual, club (5 seconds per move), strong
club (15 s), expert (30 s), tournament (1 minute) and analysis (3 minutes).

**Moves.** Type the from and to squares, for example `e2e4`, and press RETURN. To **promote**,
add the piece: `e7e8q` (queen), `r` (rook), `b` (bishop) or `n` (knight); in Spanish `d`, `t`,
`a` or `c`. To **castle**, move the king two squares, for example `e1g1`.

![Chess 80 Column: the computer plays itself](img/chess80-juego.png){: .pantalla }

**Keys** (a letter and RETURN; in Spanish, the ones that differ in brackets):

| Key | What it does |
|---|---|
| U | Undo the last move |
| N | New game |
| M | The computer moves now (or takes over your side) |
| H (P) | A hint |
| V | Flip the board |
| C | Board colours |
| S | Sound on or off |
| G / L | Save or load the game (slots 1 to 3) |
| Q | Quit |

While the computer is thinking, any key makes it move at once.

**Historical games.** World championship games since 1886, the 1950 Candidates tournament and,
on the D81, up to 2024, the 1950 women's world championship and some of Seong Je's own games.
Use cursor up and down and RETURN to choose one; cursor right and left step through it move by
move. And **J** lets you keep playing against the computer from that position.

![The historical games](img/chess80-historicas.png){: .pantalla }

**How it thinks.** It searches with alpha-beta and iterative deepening, with a transposition
table, null move and other techniques of modern chess programs. It weighs material, pawn
structure, the bishop pair, rooks on open files and king shelter, and opens from a 178-line book
taken from world championship games.

![Chess 40 Column, on the 40-column screen](img/chess40-juego.png){: .pantalla-chica }

</div>

<div class="caja" markdown="1">

## EXTRA: KALEIDO80 SOLAR

![Kaleido80 Solar running](img/kaleido-juego.png){: .pantalla-derecha }

*80 columns · on-screen texts in Spanish*

Not a game: a **full-screen kaleidoscope** to watch for a while. It draws shapes that open out
from the centre in the colours you choose. To use it, power on the Commodore 128 with the
**40/80** key down (otherwise it asks you to) and press RETURN on its title screen.

| Keys | What they choose |
|---|---|
| 1 to 9 and 0 | The shape: circle, square, rhombus, hexagon, octagon, cross, ellipses, star or rectangle |
| Q to P | The colours, from the centre outwards (ten combinations) |
| Z to M | The character it draws with; comma, a mix (the default) |
| A to J | The drawing speed, from very slow to maximum (the default) |

Any other key, or RUN/STOP, quits. Each change is shown for three seconds on a red line.

</div>

<div class="salto"></div>

<div class="contratapa" markdown="1">

<p class="creditos">All the programs in the Seong Je Pack were created by <b>Seong Je Park</b>,
of Retro Informática Paraguay, in 2026.<br>
Made possible with <b>Claude</b>, by Anthropic.<br>
Published by <b>RIPworx</b>.</p>

<p class="creditos">Find more games for the Commodore 128, like <i>Creepin' Crates</i> and
<i>Pothole Rush</i>, at <b>ripworx.dev</b>.</p>

![RIPWORX](img/ripworx.png){: .contratapa-logo }

<p class="version">Seong Je Pack manual 1.0 · December 2026</p>

<p class="contratapa-legal">You may copy and share the pack and this manual, free of charge and
for non-commercial purposes, unchanged and crediting its author: Creative Commons BY-NC-ND 4.0
licence (creativecommons.org/licenses/by-nc-nd/4.0/). Commodore 128 is a registered trademark of
its respective owner.</p>

<p class="contratapa-pie"><span>© 2026 Seong Je Park</span><span>Made in Paraguay</span></p>

</div>
