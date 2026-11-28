"""Makes images/9front-state.bin.zst: boots 9front in index.html?setup, answers the
start questions, restarts rio with a writable home folder and saves the running PC.

Needs Python with Playwright (pip install playwright; playwright install chromium)
and zstd. Start a web server in this folder first:

    python3 -m http.server 8765
    python3 make-state.py

The screenshots of each step are saved in state-steps/.
"""
import asyncio, os, subprocess, tempfile, time
from playwright.async_api import async_playwright

ROOM = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOM, "state-steps"); os.makedirs(OUT, exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        page = await b.new_page(viewport={"width": 1024, "height": 768}, accept_downloads=True)
        page.on("pageerror", lambda e: print("pageerror:", e, flush=True))
        await page.goto("http://127.0.0.1:8765/?setup")
        text = lambda: page.evaluate("document.querySelector('#screen > div').innerText")
        enter = lambda: page.evaluate("emulator.keyboard_send_text('\\n')")
        async def wait_for(s, t=120):
            end = time.time() + t
            while time.time() < end:
                if s in await text(): return
                await asyncio.sleep(0.5)
            raise RuntimeError("timeout waiting for " + s)
        for prompt in ["bootargs is", "user[glenda]", "vgasize is", "monitor is"]:
            await wait_for(prompt); await asyncio.sleep(1); await enter(); print("answered", prompt, flush=True)
        await asyncio.sleep(5); await enter(); print("answered mouseport", flush=True)
        await asyncio.sleep(25)
        await page.screenshot(path=os.path.join(OUT, "s1-rio.png"))
        # move the Plan 9 pointer into the terminal window, in small steps
        for i in range(150):
            await page.evaluate("emulator.bus.send('mouse-delta', [2, -2])")
            await asyncio.sleep(0.01)
        await asyncio.sleep(0.5)
        await page.evaluate("emulator.bus.send('mouse-click', [true, false, false])")
        await asyncio.sleep(0.2)
        await page.evaluate("emulator.bus.send('mouse-click', [false, false, false])")
        await asyncio.sleep(2)
        # The CD is read-only. Restart rio with a writable home folder: new files go
        # to /tmp/home (in memory), the files on the CD stay visible.
        await page.evaluate("type('kill rio | rc\\n')")
        await asyncio.sleep(6)
        await page.screenshot(path=os.path.join(OUT, "s2a-console.png"))
        await page.evaluate("type('echo linear >/dev/mousectl; mkdir -p /tmp/home; bind -bc /tmp/home /usr/glenda; cd; rio -i riostart\\n')")
        await asyncio.sleep(25)
        click = "emulator.bus.send('mouse-click', [%s, false, false])"
        await page.evaluate(click % "true"); await asyncio.sleep(0.2)
        await page.evaluate(click % "false"); await asyncio.sleep(2)
        await page.screenshot(path=os.path.join(OUT, "s2-selected.png"))
        async with page.expect_download(timeout=120000) as dl:
            await page.evaluate("""async () => {
                const state = await emulator.save_state();
                const a = document.createElement('a');
                a.href = URL.createObjectURL(new Blob([state]));
                a.download = 'state.bin'; a.click();
            }""")
        d = await dl.value
        raw = os.path.join(tempfile.mkdtemp(), "state.bin")
        await d.save_as(raw)
        print("state bytes", os.path.getsize(raw), flush=True)
        await b.close()
    dst = os.path.join(ROOM, "images", "9front-state.bin.zst")
    subprocess.run(["zstd", "-q", "-f", "-19", raw, "-o", dst], check=True)
    print("compressed", os.path.getsize(dst), flush=True)

asyncio.run(main())
