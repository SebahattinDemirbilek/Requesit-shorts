"""Render a Short from a spec JSON: frames -> mp4 with generated music.

Usage:
  python3 tools/make_short.py specs/<date>-<slug>.json            # full render -> videos/<date>-<slug>.mp4
  python3 tools/make_short.py specs/<file>.json --preview          # 5 stills -> /tmp/preview.jpg (contact sheet)
"""
import asyncio, json, os, shutil, subprocess, sys
from playwright.async_api import async_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec_path = os.path.abspath(sys.argv[1])
preview = '--preview' in sys.argv
spec = json.load(open(spec_path, encoding='utf-8'))
name = os.path.splitext(os.path.basename(spec_path))[0]
frames = f'/tmp/frames-{name}'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.add_init_script(f'window.SPEC = {json.dumps(spec)};')
        await pg.goto(f'file://{REPO}/template/index.html')
        await pg.evaluate('document.fonts.ready')
        dur = await pg.evaluate('window.DURATION')
        if preview:
            shots = []
            for k in range(int(dur // 3)):
                t = k * 3 + 2.4
                await pg.evaluate(f'render({t})')
                path = f'/tmp/prev-{k}.jpg'
                await pg.screenshot(path=path, type='jpeg', quality=60)
                shots.append(path)
            from PIL import Image
            ims = [Image.open(s).resize((270, 480)) for s in shots]
            sheet = Image.new('RGB', (270 * len(ims), 480))
            for i, im in enumerate(ims):
                sheet.paste(im, (i * 270, 0))
            sheet.save('/tmp/preview.jpg')
            print('/tmp/preview.jpg')
        else:
            shutil.rmtree(frames, ignore_errors=True); os.makedirs(frames)
            for f in range(round(dur * 30)):
                await pg.evaluate(f'render({f / 30})')
                await pg.screenshot(path=f'{frames}/{f:04d}.jpg', type='jpeg', quality=92)
        await b.close()
        return dur

dur = asyncio.run(main())
if not preview:
    seed = int(''.join(c for c in name if c.isdigit())[:8] or '1')
    wav = f'/tmp/{name}.wav'
    subprocess.run([sys.executable, f'{REPO}/tools/music.py', wav, str(dur), str(seed)], check=True)
    out = f'{REPO}/videos/{name}.mp4'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f'{frames}/%04d.jpg', '-i', wav,
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', out], check=True)
    print(out)
