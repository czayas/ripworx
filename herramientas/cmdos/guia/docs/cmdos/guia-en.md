# Introduction {.intro #introduction}

Congratulations on choosing CMD-OS, a DOS-style working environment for your Commodore 128.
CMD-OS (Command-OS) boots from a disk in the 1571, uses the 80-column screen of the VDC chip and
runs the processor at 2 MHz, twice the usual speed. From its command line you handle your disk
drives by letter, like on a PC of the eighties: `A:`, `B:`, `C:`, `D:`.

CMD-OS is the work of Oscar Flor, “Crazy Retro Boy”, a member of Retro Informática Paraguay, who
created it with the help of Codex, by OpenAI. We at RIPworx wrote this guide so you can make the
most of it even if you have never used a command line.

Let’s see what awaits you. Besides the commands to list, copy, rename, delete and check files,
CMD-OS comes with four applications:

- **EDIT**, a text editor with menus, for notes, letters or batch files.
- **BASIC**, an editor and compiler for a simple BASIC, with two sample games.
- **COMPOSE**, a “tracker” to compose music for the SID sound chip.
- **PLAY**, which plays songs in SIDPlayer format, with the words to sing along.

If you have expanded memory (a REU, like the Commodore 1750, or a GeoRAM or NeoRAM), CMD-OS uses
it as one more drive, `M:`, as fast as a RAM disk, and lets you **suspend** an application to
come back to it later, as if you switched windows.

If you just want to get started, chapter 1 explains how to boot it and chapter 2 your first
commands. You can read the rest as you need it. And if you get lost, type `help`: CMD-OS has its
own help, in seven pages.

Welcome to a new way of using your Commodore 128!

::: nota
This guide describes CMD-OS version @VERSION@, the one the `ver` command shows. The screenshots
were taken in the VICE emulator (x128), with the English edition.
:::

# Getting started {#start}

## What you need {#need}

- A **Commodore 128** (or a 128D) in its native mode, not in 64 mode.
- An **80-column monitor** connected to the RGBI output, or an adapter from that output to a
  modern monitor.
- A **1571 disk drive** as device 8, or something that emulates one. CMD-OS comes in a D71 disk
  image, the double-sided format of the 1571.
- Optional: more drives (devices 9, 10 and 11), **expanded memory** (a REU from 128 KB to 16 MB,
  or a GeoRAM or NeoRAM from 512 KB to 4 MB) and a second SID chip for stereo music.

On a modern computer, the **VICE** emulator, with its `x128` program, provides all of that.

## What’s included {#included}

| File | What it is |
|---|---|
| `cmd-os.d71` | The boot disk, in English. |
| `cmd-os-es.d71` | The boot disk, in Spanish. |
| `CMD-OS-Users-Guide-EN.pdf` | This guide. |
| `CMD-OS-Guia-del-usuario-ES.pdf` | This guide, in Spanish. |
| `LICENSE.txt` | The MIT licence of CMD-OS. |

Each disk holds a single language: the system, its applications and the help. Choose the one you
prefer. Both include two sample programs for BASIC, `circuit.bas` and `sky-arc.bas`.

## Booting on a Commodore 128 {#boot-c128}

1. With the computer off, connect the 80-column monitor and set the 1571 as device 8.
2. Write the `cmd-os.d71` image to a double-sided floppy (for example with a ZoomFloppy from your
   PC), or put it on a device that emulates a 1571.
3. Insert the disk, press down the {40/80} key (to use the 80 columns) and power on the computer.

The Commodore 128 finds the boot disk and loads CMD-OS by itself. While it loads, you will see the
CMD-OS logo and a moving colour bar.

![CMD-OS loading](img/en-cargando.png){.pantalla}

::: nota
Always leave the boot disk in device 8: CMD-OS goes back there for its command interpreter and
its applications.
:::

## Booting in VICE {#boot-vice}

In VICE, the `x128` emulator acts as a Commodore 128. The simplest way is to start it from the
command line with everything CMD-OS needs:

```text
x128 -drive8type 1571 -8 cmd-os.d71 -80col
```

`-drive8type 1571` puts a 1571 in device 8, `-8` inserts the disk and `-80col` shows the VDC
screen. To try expanded memory, add `-reu -reusize 16384` (a 16 MB REU) or
`-georam -georamsize 4096` (a 4 MB GeoRAM).

From the VICE menus it is the same: in *Settings → Peripheral devices → Drive* choose the 1571 for
device 8, insert the disk with *File → Attach disk image → Drive 8*, and restart the machine from
the *Machine → Reset* menu.

## The startup screen {#startup-screen}

When it finishes loading, CMD-OS tells you what it found: the 80-column screen and its video
memory, the processor speed, the connected drives and, if there is one, the expanded memory.

![CMD-OS ready to work](img/en-arranque.png){.pantalla globo="The prompt: CMD-OS is waiting for a command" globo-x="18%" globo-y="58%"}

The last line, `CMD-OS A:>`, is the **prompt**. It tells you that CMD-OS is waiting for a command
and that the active drive is `A:`.

# First commands {#first}

## Typing a command {#typing}

A command is an order for the computer. You type it next to the prompt and press {RETURN}. Try
this one:

```text
ver
```

`ver` shows the CMD-OS version and the machine it runs on: the processor, the screen, the
expanded memory and the active drive.

![The ver command](img/en-ver.png){.pantalla}

In this guide commands are in lower case, as you type them on the Commodore without the {SHIFT}
key. If you make a mistake, erase with {INST/DEL} and fix it before pressing {RETURN}.

Three helpers for the command line:

- {F3} brings back the last command, to fix or repeat it.
- `cls` clears the screen.
- `status` shows the code the last program ended with (0 if all went well).

## Help {#help}

Type `help` or press the {HELP} key of the Commodore 128. Help has seven pages: the console and
drives, files, programs and batch files, EDIT, BASIC and BASRUN, COMPOSE and PLAY, and expanded
memory.

![The first page of help](img/en-help.png){.pantalla}

{RETURN} goes to the next page and {ESC} takes you back to the command line.

## Memory {#mem}

`mem` shows how CMD-OS uses the memory of the Commodore 128: bank 0, where the system lives, and
bank 1, with 44 KB for the big applications. It has two pages: {RETURN} goes to the next one and
{ESC} goes back.

![The memory map](img/en-mem.png){.pantalla}

You don’t need to understand it to use CMD-OS, but it is handy if you want to know what goes on
inside.

## Switching off {#switch-off}

Before switching the computer off, save your documents and type:

```text
exit
```

`exit` tells you when you can switch off. If you left applications suspended in expanded memory
(chapter 7 explains what that is), it lists them and asks you to confirm.

# Drives and files {#drives}

## The drives {#letters}

Think of each drive as a filing cabinet. CMD-OS gives each one a letter:

| Drive | What it is |
|---|---|
| `A:` | Device 8 on the serial bus: the boot disk. |
| `B:` | Device 9. |
| `C:` | Device 10. |
| `D:` | Device 11. |
| `M:` | The expanded memory, if any (chapter 7). |

To change the active drive, type its letter and the colon, for example `b:`. The prompt changes to
`CMD-OS B:>`. A full stop (`.`) means “the active drive”.

## Seeing what is on a disk {#dir}

`dir` shows the files on the active drive: how many blocks each one takes, its size in KB, its
type and its name. At the end, the space used and free.

![The directory of the boot disk](img/en-dir.png){.pantalla}

You can ask for the directory of another drive without changing the active one, and choose what
to show:

| Command | What it does |
|---|---|
| `dir b:` | The directory of `B:`. |
| `dir *.cmd` | Only the files ending in `.cmd`. |
| `dir /w` | Only the names, in columns. |
| `dir /b` | Only the names, one per line. |
| `dir /p` | Pauses at each full screen. |

## File names {#names}

A name can have up to 16 characters, counting the full stop and the extension. Use letters,
digits, hyphens and underscores, and type names as `dir` shows them.

There are three kinds of files: **PRG** (programs), **SEQ** (sequential, like texts) and **USR**.
CMD-OS applications are PRG files with the `.cmd` extension; EDIT texts are SEQ files with the
`.txt` extension.

**Wildcards** name several files at once: `*` stands for any number of characters and `?` for
just one. `*.txt` is every text; `note?.txt` is `note1.txt`, `note2.txt` and so on.

## Copy, rename and delete {#copy}

| Command | What it does |
|---|---|
| `copy b:notes.txt b:copy.txt` | Copies a file. |
| `copy *.bas m:` | Copies every `.bas` to `M:`, with the same names. |
| `ren b:copy.txt old.txt` | Renames a file, on the same drive. |
| `del b:old.txt` | Deletes a file. `erase` does the same. |
| `del *.bak /p` | Asks before deleting each file. |

`copy` copies PRG, SEQ and USR files, and never writes over a file that already exists: if the
destination is there, choose another name. `del *` and `del *.*` ask for confirmation before
deleting everything.

::: nota
Look after the boot disk. Before deleting with wildcards, use `dir` with the same pattern to see
which files will go. And don’t delete `boot`, `kernel`, `shell` or the applications.
:::

## Checking a disk {#chkdsk}

If you suspect a disk has a problem, `chkdsk` checks and repairs it:

```text
chkdsk a:
```

On disk drives, `chkdsk` uses the drive’s own DOS validation, which can discard files that were
left open. On `M:` it repairs block chains and recovers lost blocks, and tells you how many files
it had to shorten. `chkdsk .` checks the active drive.

# EDIT, the text editor {#edit}

## Opening and writing {#edit-open}

EDIT writes and reads text (SEQ) files of up to 31 KB. To start a document:

```text
edit notes
```

If `notes.txt` exists, EDIT opens it; if not, it starts an empty document and suggests that name
when you save. EDIT adds `.txt` when you give no extension. With `edit` alone you start a document
without a name.

![A list in EDIT](img/en-edit.png){.pantalla}

At the top is the menu bar; at the bottom, the file name, whether there are unsaved changes
(`* Modified`) and how many bytes you use out of those available.

## The menus {#edit-menus}

{F7} opens the **File**, **Edit** and **Help** menus. Move with the arrow keys, choose with
{RETURN} and close with {ESC}. Each item shows its keyboard shortcut.

![The Edit menu](img/en-edit-menu.png){.pantalla}

{HELP} (or **Help → Help**) opens a yellow window with the keys. **Help → About** shows the
program’s name and its author.

## Saving and opening {#edit-save}

{F3} saves. The first time, EDIT asks for the name; if the document already has one, it suggests
it. {F1} opens another document.

![Saving a document](img/en-edit-guardar.png){.pantalla}

In the open and save windows, the drive comes before the name: {F2} changes it. If you press
{RETURN} (or {F1}) with an empty name, you get the list of the SEQ files on that drive.

## EDIT keys {#edit-keys}

| Keys | What they do |
|---|---|
| {F1} / {F3} | Open / save. |
| {F7} | The menus. |
| {F2} / {F4} | Start / end of the document. |
| {F6} / {F8} | Start / end of the line. |
| {CTRL} + {U} / {CTRL} + {D} | One page up / down. |
| {TAB} | Four spaces. |
| {F5} | Marks the start of a selection. |
| {CTRL} + {C} / {X} / {V} | Copy / cut / paste the selection. |
| {ESC} | Cancels the selection. |

To copy a piece of text: put the cursor at the start, press {F5}, move the cursor to the end and
press {CTRL} + {C}. Then, where you want it, {CTRL} + {V}. It holds 512 bytes.

# BASIC, to program {#basic}

## A sample game {#basic-sample}

BASIC is an editor and a compiler for a simple BASIC. The disk comes with two sample games. Open
the first one:

```text
basic circuit.bas
```

![circuit.bas in the BASIC editor](img/en-basic.png){.pantalla}

The editor works like EDIT: {F1} opens, {F3} saves the source program (`.bas`) and {F7} opens the
menus, which here add the **Run** menu.

![The Run menu](img/en-basic-menu.png){.pantalla}

## Compiling and running {#basic-run}

- **Run → Compile** ({CTRL} + {B}) turns the program into a `.prg` file that runs fast.
- **Run → Run** ({CTRL} + {R}) compiles it, saves it and runs it straight away.

Choose **Run** and play: `circuit` is a snake that collects relays, with {W}, {A}, {S} and {D}.
{ESC} stops it; when it ends, {RETURN} or {ESC} take you back to the editor.

![circuit, compiled and running](img/en-circuit.png){.pantalla}

If the compiler finds an error, it tells you in a window and, when you close it, the cursor goes
to the line with the problem.

A compiled program runs from the command line with `basrun circuit.prg`, with `circuit.prg` or
with just `circuit`. The other sample, `sky-arc.bas`, is a two-player game.

## The language {#basic-language}

One statement per line, with increasing line numbers from 1 to 65535. Numbers are integers, from
−32768 to 32767.

| Statement | What it does |
|---|---|
| `A=4`, `LET X(A)=7` | Variables A to Z, and one list each (A() to Z()) with indices 0 to 127. |
| `+ - * / MOD` | Arithmetic. Division drops the decimals. |
| `= <> < <= > >=` | Comparisons give 1 (true) or 0 (false). |
| `IF A>4 THEN 100`, `GOTO 100` | Jump to a line. |
| `GOSUB 100`, `RETURN` | Call a subroutine and return (up to 32 nested calls). |
| `PRINT "Score ";A` | Print. A final `;` keeps the cursor on the same line. |
| `CLS`, `LOCATE 4,10` | Clear the screen; move the cursor to row 4, column 10. |
| `K=KEY()` | The key pressed, or 0 if there is none. |
| `R=RND(10)` | A random number from 0 to 9. |
| `WAIT 5` | Wait five video frames. |
| `REM`, `'`, `END` | A comment; the end of the program. |

A source program can take up to 12 KB, with up to 256 lines; the compiled one, up to 8 KB.

# COMPOSE and PLAY, the music {#music}

## The grid {#grid}

COMPOSE is a “tracker”: instead of the staff, music is written on a grid where time runs from top
to bottom. Each row is a sixteenth note and each column is a voice of the SID chip: `SID1-1`,
`SID1-2` and `SID1-3` are the three voices of the first one, and the other three belong to a
second SID, if you have one.

```text
compose
```

| Note value | Rows |
|---|---|
| Sixteenth | 1 |
| Eighth | 2 |
| Quarter | 4 |
| Half | 8 |
| Whole | 16 |

## Your first tune {#tune}

The bottom row of the keyboard holds the notes: {Z} C, {S} C♯, {X} D, {D} D♯, {C} E, {V} F, {G}
F♯, {B} G, {H} G♯, {N} A, {J} A♯ and {M} B. {<} and {>} change the octave. After each note the
cursor moves down one row; for a quarter note, move three more with the arrow key.

This is how Beethoven’s *Ode to Joy* begins, in quarter notes: E, E, F, G, G, F, E, D…

![The Ode to Joy in COMPOSE](img/en-compose.png){.pantalla}

The `...` sustain the previous note of that voice. {SPACE} cuts it (`===`) and {INST/DEL} clears
the cell. {F5} plays the song from the start; {ESC} stops it.

## The COMPOSE menus {#compose-menus}

{F7} opens the **File**, **Song** and **Help** menus.

![The Song menu](img/en-compose-menu.png){.pantalla}

**Song** holds, among other things, the **order** of the patterns (each pattern has 32 rows, two
bars of 4/4), the **waveform** of each voice (triangle, sawtooth, pulse or noise), the second SID
output, the **subtitles** to sing along, and the shortcuts to lengthen ({CTRL} + {I}) or shorten
({CTRL} + {K}) a note. {+} and {−} change the tempo.

{F3} saves the song in SIDPlayer format, the one of the Commodore music programs of the eighties:
a `.mus` file with the voices of the first SID, a `.str` with those of the second and, if there
are words, a `.wds`.

![Saving the song](img/en-compose-guardar.png){.pantalla}

## PLAY {#play}

PLAY plays SIDPlayer songs from the command line, with a bar per voice that moves with the music,
and the words if there are any:

```text
play oda
```

![PLAY playing the Ode to Joy](img/en-play.png){.pantalla}

To use the second SID, add its address: `play oda d420`. {ESC} or {RUN/STOP} stop the music.

# Expanded memory {#memory}

## The M: drive {#drive-m}

If your Commodore 128 has a REU (from 128 KB to 16 MB) or a GeoRAM or NeoRAM, CMD-OS detects it at
startup and uses it as one more drive, `M:`. The first time it needs formatting:

```text
format m:
```

CMD-OS asks before erasing anything: press {Y} to go on (in the Spanish edition, {S}).

![Formatting expanded memory](img/en-format.png){.pantalla}

From then on, `M:` works like any disk, only much faster: `m:` selects it, `dir` shows what it
holds and `copy` moves files back and forth.

![Files on M:](img/en-dir-m.png){.pantalla}

::: nota
What is on `M:` is lost when you switch off, unless your cartridge (or VICE) keeps the memory.
Before switching off, copy what you want to keep to a disk.
:::

## Suspending and resuming {#sessions}

With `M:` ready, you can leave an application open, go back to the command line and pick it up
later where you left it. From EDIT, COMPOSE or the command line, press {ALT} + {TAB} (in VICE, if
your computer keeps that combination for itself, use {CTRL} + {Y}).

![Switching sessions](img/en-sesion.png){.pantalla}

Choose **Shell** to suspend the application and return to the command line, or a suspended
session to resume it. Each session carries its application’s name and a number, like `edit0` or
`compose0`. **Discard** deletes a session, after asking you.

A session saves the state of the application, not your document: save the file too.

# Programs and batch files {#programs}

## Running programs {#run}

To run a CMD-OS application or a program compiled with BASIC, its name is enough. CMD-OS looks
first for a `.bat`, then for a `.cmd` and last for a `.prg`. `run` does the same, and works for
programs on another drive: `run b:game.prg`. With `a:compose` you use an application from the boot
disk while the active drive stays another one.

## The usual programs {#run128}

Ordinary Commodore programs leave CMD-OS and run on their own:

| Command | What it does |
|---|---|
| `run128 b:program.prg` | Runs a Commodore 128 program, with BASIC 7.0. |
| `run64 b:game.prg` | Switches to 64 mode and runs a Commodore 64 program. |

If the name has spaces, put it in quotes: `run64 b:"my game.prg"`. For `run64`, use the 40-column
output. To return to CMD-OS, restart the machine in 128 mode with the boot disk inserted.

## Batch files {#batch}

A batch file is a list of commands that CMD-OS runs one after another. You write it with EDIT and
save it with the `.bat` extension:

```text
@echo off
rem My first batch file
echo Program listing
dir *.cmd /w
pause
```

Save it as `list.bat` and run it with `list` or with `run list.bat`.

![A batch file at work](img/en-bat.png){.pantalla}

| Statement | What it does |
|---|---|
| `echo text` | Prints the text. `@echo off` stops showing the commands. |
| `rem` | A comment. |
| `pause` | Waits for a key. |
| `%1` … `%9` | The arguments: with `run find.bat *.txt`, `%1` is `*.txt`. |
| `shift` | Shifts the arguments one place. |
| `call other.bat` | Runs another batch file and comes back. |
| `goto end` | Jumps to the line that starts with `:end`. |
| `if exist file …` | Does something if the file exists (`if not exist`, if it doesn’t). |
| `if errorlevel 1 …` | Does something if the last program ended with a code of 1 or more. |

Each line can have up to 79 characters, and up to three batch files can be active at once.

# Appendices {.apendices #appendices}

## A. All the commands {#appendix-commands}

| Command | What it does |
|---|---|
| `a:` … `d:`, `m:` | Selects the active drive. |
| `dir [drive:][pattern] [/b] [/w] [/p]` | Lists files. |
| `copy source [destination]` | Copies PRG, SEQ and USR files. |
| `ren source destination` | Renames files on the same drive. |
| `del [drive:]pattern [/p]`, `erase` | Deletes files. |
| `chkdsk drive:` | Checks and repairs a disk or `M:`. |
| `format m: [/f]` | Formats expanded memory (`/f`: even if it is in use). |
| `run [drive:]name [arguments]` | Runs a program or a batch file. |
| `run128`, `run64` | Runs an ordinary C128 or C64 program. |
| `edit [file]` | The text editor. |
| `basic [file.bas]`, `basrun program.prg` | The BASIC editor and compiler; running the compiled program. |
| `compose [song]`, `play song [sid]` | Composing and playing music. |
| `ver`, `mem`, `status` | The version, the memory and the last exit code. |
| `cls` | Clears the screen. |
| `help` | Help. |
| `exit` | Gets the machine ready to switch off. |

## B. If something goes wrong {#appendix-problems}

| Problem | What to check |
|---|---|
| The prompt does not appear. | 128 mode, the 80-column output and the boot disk in device 8, which must be a 1571. |
| A file cannot be found. | The drive, the name, the extension and the type. Look with `dir`. |
| `M:` is not there. | That the expanded memory is connected (and enabled in VICE), detected at startup and formatted. |
| `run64` leaves the screen black. | Switch to the 40-column output. |

## C. A few words {#appendix-glossary}

| Word | What it means |
|---|---|
| **IEC** | The Commodore serial bus, where the disk drives connect. |
| **VDC** | The 80-column screen chip of the Commodore 128. |
| **SID** | The Commodore sound chip. |
| **REU** | A memory expansion (RAM Expansion Unit), like the Commodore 1750. |
| **PRG**, **SEQ** | Program file; sequential file (a text, for example). |
| **CMDP** | The format of CMD-OS applications (the `.cmd` files). |

## D. About CMD-OS {#appendix-credits}

CMD-OS was created by **Oscar Flor** (“Crazy Retro Boy”), of Retro Informática Paraguay, with the
help of **Codex**, by OpenAI. It is free software, under the MIT licence: its source code, with a
guide for anyone who wants to write applications for CMD-OS, is at github.com/odflor/cmdos.

RIPworx wrote this guide with the help of **Claude**, by Anthropic, from Oscar’s documentation
and from tests in the VICE emulator.
