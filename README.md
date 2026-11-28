# Computer Room: Plan 9

[9front](https://9front.org), a version of the Plan 9 operating system from Bell Labs,
running in the browser. The PC is emulated by [v86](https://github.com/copy/v86).
Nothing has to be installed. Open the page, and Plan 9 is already running.

## Mouse and keys

Plan 9 uses three mouse buttons:

| Button | Laptop | What it opens |
|---|---|---|
| Left | click | selects text, selects a window |
| Middle | **Alt + click** (Option on a Mac) | the text menu: cut, paste, snarf (copy), plumb, look, send, scroll |
| Right | right click, **Cmd + click** or **Ctrl + click** | the window menu: New, Resize, Move, Delete, Hide |

- **First click on the screen:** the browser pointer is hidden, and the Plan 9 pointer
  follows the mouse. Press **Esc** to get the browser pointer back.
- **Keys** go to the window that was clicked last.
- **Keyboard layouts:** every key types the character printed on it, also on German keyboards.
  ä ö ü ß é are typed into Plan 9 as well.
- **Paste:** Cmd+V or Ctrl+V types the copied text into Plan 9.
  Copying text out of Plan 9 into other programs does not work.
- **Ctrl + letter** goes to Plan 9, for example Ctrl+U deletes the line, Ctrl+W deletes a word.
- **Cmd + letter** stays with the browser (Cmd+R reloads the page).

## Examples

Click the white terminal window, type a command and press Enter.
Longer examples can be copied from here and pasted with Cmd+V.

### Commands

```
date
cal
echo '2+2*3' | hoc
lc /bin/games
ps
```

![date, cal and hoc in the terminal](pictures/commands.png)

| Command | What it does |
|---|---|
| `date` | prints the date and time |
| `cal` | prints a calendar for this month |
| `hoc` | a calculator |
| `lc` | lists files in columns |
| `ps` | lists the running programs |

The date is the moment the saved state was made, so it is not today's date.

### Everything is a file

In Plan 9 the window, the clipboard and the system settings are files.
Read them with `cat`, change them with `echo`.

```
cat /env/user
echo -n hello >/dev/label
echo copied >/dev/snarf
cat /dev/snarf
ns | sed 4q
```

![reading and writing files in /env and /dev](pictures/files.png)

| File or command | What it is |
|---|---|
| `/env/user` | the user name, `glenda` |
| `/dev/label` | the name of the window |
| `/dev/snarf` | the clipboard ("snarf" is the Plan 9 word for copy) |
| `ns` | lists which folders are joined into which (the namespace) |

### 10 PRINT

```
awk 'BEGIN{srand(); for(i=0;i<1200;i++) printf (rand()<.5?"/":"\\")}'; echo
```

![a maze of / and \ characters](pictures/10print.png)

The window is filled with a maze of 1200 random `/` and `\` characters.

### A C program

Copy all six lines and paste them into the terminal:

```
cat >hello.c <<'EOF'
#include <u.h>
#include <libc.h>
void main(void){ print("hello from C\n"); exits(nil); }
EOF
8c hello.c && 8l -o hello hello.8 && ./hello
```

![the C program is compiled and prints hello from C](pictures/c-program.png)

| Step | What it does |
|---|---|
| `cat >hello.c <<'EOF'` … `EOF` | writes the lines in between into the file `hello.c` |
| `8c hello.c` | compiles `hello.c` into `hello.8` (8 is the Plan 9 code for the 386 processor) |
| `8l -o hello hello.8` | links `hello.8` into the program `hello` |
| `./hello` | runs the program |

### Programs in their own windows

```
window -r 640 20 1010 380 games/catclock
window -r 20 440 620 750 paint
window -r 640 390 1010 750 games/mines
```

![a cat clock, paint and minesweeper in three windows](pictures/windows.png)

- The four numbers are the corners of the new window: left, top, right, bottom.
- Keys go to the new window. Click the terminal again before typing the next command,
  or put several commands on one line with `;` between them.
- More games: `sokoban`, `sudoku`, `mahjongg`, `4s`, `5s`, `glendy`, `memo`, `mandel`, `juggle`.
  `lc /bin/games` lists all of them.

### acme

```
window -r 20 20 1004 748 acme /sys/doc
```

![acme with the folder /sys/doc open](pictures/acme.png)

acme is the text editor of Plan 9. The original Plan 9 papers are in `/sys/doc`.

- Middle-click (Alt+click) a word to run it as a command, for example `Del` closes a file.
- Right-click (Cmd+click) a file name to open it.
- `sam hello.c` opens the other Plan 9 editor.

### Windows with the mouse

Right-click (Cmd+click) the grey background and choose **New**, then drag a rectangle.
A new terminal is opened in the rectangle. The same menu has **Resize**, **Move**,
**Delete** and **Hide**.

### Known problems

- `fortune` prints an error.
- `games/life` opens nothing.
- `games/doom` needs a game file that is not on the CD.
- After `cat /dev/wctl` is run a second time, the window waits and nothing can be typed.
  Press Delete (fn + delete on a Mac laptop) to stop it. Delete stops any program in the terminal.
- The PC has no network.

## Saving

Files can be written anywhere in the home folder `/usr/glenda`. They are kept in memory,
so **reloading the page deletes them**. Copy text out by selecting it and taking a screenshot,
or keep your programs in a text file on your computer and paste them in.

## What's in this folder

| File | What it is |
|---|---|
| `index.html` | The page: starts v86, scales the screen, and changes the mouse buttons and keys. |
| `v86/` | The PC emulator (`libv86.js`, `v86.wasm`), version 0.5.473 (BSD licence, see `v86/LICENSE`). |
| `bios/` | SeaBIOS and the VGA BIOS from the v86 repository (LGPL). |
| `images/9front/` | The 9front CD (`9front-11952.386.iso`), split into 472 compressed parts of 1 MB. Only the parts that are needed are downloaded, when they are needed. |
| `images/9front-state.bin.zst` | The saved PC with Plan 9 running (5.6 MB). |
| `pictures/` | The screenshots in this README. |
| `setup.sh` | Splits a 9front CD image into the parts in `images/9front/`. |
| `make-state.py` | Makes a new saved state. |

## Hosting

The folder is a static website, about 215 MB. On GitHub Pages:

1. Create a public repository and push the contents of this folder.
2. Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
3. The page is at `https://<username>.github.io/<repository>/`.

The first visit downloads about 8 MB. Each program that is opened for the first time loads
a few more parts of the CD.

**Offline in the classroom:** start a web server in this folder, then open http://localhost:8000.

```
python3 -m http.server 8000
```

## Making a new saved state

The saved state is a copy of the whole PC: memory, screen and open windows. To change what
students see when the page opens (another 9front version, other windows):

1. Download a 386 CD image from https://9front.org/iso/ and unpack it (`gunzip`).
2. Split it into parts: `sh setup.sh 9front-XXXXX.386.iso` (needs `zstd`).
   This also writes the image size into `index.html`.
3. Start a web server: `python3 -m http.server 8765`
4. Make the state: `python3 make-state.py` (needs Python with Playwright).
   The script boots the CD, answers the start questions with their defaults
   (1024×768 screen, PS/2 mouse) and turns off mouse acceleration. Then it restarts the
   window system rio with a writable home folder and saves the PC. Screenshots of each step
   are saved in `state-steps/`.

To do the same by hand, open `index.html?setup`, set up Plan 9, and run this in the browser console:

```
emulator.save_state().then(s => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([s])); a.download = "state.bin"; a.click(); })
```

Then compress the file with `zstd -19 state.bin -o images/9front-state.bin.zst`.

## Licences

9front and Plan 9 from Bell Labs are MIT-licensed. v86 is BSD-licensed. SeaBIOS and the
VGA BIOS are LGPL-licensed.
