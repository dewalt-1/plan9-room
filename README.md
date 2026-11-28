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
