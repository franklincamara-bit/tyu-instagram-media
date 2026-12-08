# Renderiza overlay.html (window.renderAt(t)) com fundo transparente para MOV com alfa (qtrle).
# Uso: python3 render_alpha.py overlay.html 19.0 overlay.mov   |   python3 render_alpha.py overlay.html stills pasta 1,6,9
import subprocess, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

html, dur, out = sys.argv[1:4]
FPS, W, H = 30, 1080, 1920
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': W, 'height': H})
    pg.goto(Path(html).resolve().as_uri())
    pg.wait_for_function('window.READY === true', timeout=30000)
    if dur == 'stills':
        os.makedirs(out, exist_ok=True)
        for t in map(float, sys.argv[4].split(',')):
            pg.evaluate(f'window.renderAt({t})')
            pg.screenshot(path=f'{out}/o_{t:.2f}.png', omit_background=True)
    else:
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'png', '-framerate', str(FPS), '-i', '-',
                               '-c:v', 'qtrle', '-pix_fmt', 'argb', out], stdin=subprocess.PIPE)
        for i in range(round(float(dur) * FPS)):
            pg.evaluate(f'window.renderAt({i / FPS})')
            ff.stdin.write(pg.screenshot(type='png', omit_background=True))
        ff.stdin.close(); ff.wait()
        print('ok' if ff.returncode == 0 else 'falhou', out)
    b.close()
