# Capas do tutorial VID-3 v3 "Biblioteca de Setups: guarde, use e compartilhe" (3 opções, 1280x720) no padrão "capa ousada" (04/11/2026).
# Uso: python3 capa3v3.py -> vid3-v3-capa-1.jpg, -2.jpg, -3.jpg
import os, asyncio
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
INTER = "/usr/share/fonts/opentype/inter"
LOGO = os.path.join(ROOT, "assets", "logo.png")
AV = {k: os.path.join(ROOT, "assets", k + ".png") for k in ("explicando", "bracos-cruzados", "joinha")}
CSS = """
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Black.otf');font-weight:900}
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Bold.otf');font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1280px;height:720px;overflow:hidden;font-family:'InterD'}
.bg{position:absolute;inset:0}
.rays{position:absolute;left:-400px;top:-700px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.07) 0 6deg,transparent 6deg 14deg);-webkit-mask-image:radial-gradient(circle at 50% 50%,#000 10%,transparent 60%)}
.t{position:absolute;font-weight:900;text-transform:uppercase;line-height:.92;letter-spacing:-2px;-webkit-text-stroke:8px #0A1640;paint-order:stroke fill;text-shadow:0 5px 0 #0A1640,0 10px 0 #0A1640,0 15px 0 rgba(10,22,64,.85),0 24px 30px rgba(0,0,0,.45)}
.w{color:#fff}.y{color:#FFD43B}
.band{position:absolute}
.band b{display:inline-block;font:900 46px 'InterD';color:#fff;padding:10px 32px 14px;border-radius:18px;transform:rotate(-3deg);border:5px solid #fff;box-shadow:0 18px 40px rgba(0,0,0,.4)}
.av{position:absolute;filter:drop-shadow(0 0 3px rgba(255,255,255,.9)) drop-shadow(0 0 22px rgba(120,190,255,.8)) drop-shadow(0 30px 40px rgba(0,0,0,.45))}
.logo{position:absolute;left:40px;bottom:30px;background:#fff;border-radius:999px;padding:12px 26px;box-shadow:0 14px 34px rgba(0,0,0,.3)}
.logo img{width:190px;display:block}
.card{position:absolute;background:#fff;border-radius:30px;box-shadow:0 30px 60px rgba(0,0,0,.45);overflow:hidden}
.lbl{font:700 20px 'InterD';letter-spacing:3px;color:#7A8499}
"""
C1 = """<div class="bg" style="background:radial-gradient(900px 700px at 40% 40%,#2F6BFF,#0B3BC4 45%,#071A5C 100%)"></div><div class="rays"></div>
<div class="t w" style="left:56px;top:56px;font-size:96px">SEU</div>
<div class="t y" style="left:56px;top:154px;font-size:96px">PLAYBOOK</div>
<div class="t w" style="left:56px;top:252px;font-size:96px">DE SETUPS</div>
<div class="card" style="left:150px;top:420px;width:560px;height:150px;transform:rotate(4deg);opacity:.9"></div>
<div class="card" style="left:125px;top:405px;width:560px;height:160px;transform:rotate(-1deg)">
 <div style="position:absolute;left:26px;top:20px;font:900 32px 'InterD';color:#0A1640">Retorno à Máxima</div>
 <div style="position:absolute;right:24px;top:22px;font:700 20px 'InterD';color:#15803D;background:#DCFCE7;border-radius:99px;padding:6px 14px">✓ Em uso</div>
 <div class="lbl" style="position:absolute;left:26px;top:76px">CRITÉRIOS · REGRAS · LINKS</div>
 <div style="position:absolute;left:26px;top:108px;font:700 22px 'InterD';color:#64748B">Biblioteca de Setups</div></div>
<img class="av" src="file://__AV1__" style="right:20px;top:40px;height:700px">
"""
C2 = """<div class="bg" style="background:radial-gradient(900px 700px at 30% 40%,#7C3AED,#5B21B6 45%,#1E0B4D 100%)"></div><div class="rays"></div>
<div class="t w" style="left:50px;top:56px;font-size:90px">MANDE SEU</div>
<div class="t y" style="left:50px;top:148px;font-size:90px">SETUP</div>
<div class="t w" style="left:50px;top:240px;font-size:90px">POR CÓDIGO</div>
<div class="card" style="left:90px;top:400px;width:640px;height:170px;transform:rotate(-2deg)">
 <div class="lbl" style="position:absolute;left:30px;top:22px">COMPARTILHAR SETUP</div>
 <div style="position:absolute;left:30px;top:62px;right:30px;height:80px;border-radius:18px;background:#EEF2FF;display:flex;align-items:center;justify-content:center;font:900 50px 'InterD';letter-spacing:6px;color:#0A1640">SETUP-AB12CD34</div></div>
<img class="av" src="file://__AV3__" style="right:30px;top:60px;height:660px">
"""
C3 = """<div class="bg" style="background:radial-gradient(900px 700px at 60% 40%,#2F6BFF,#0B3BC4 45%,#071A5C 100%)"></div><div class="rays"></div>
<div class="t w" style="left:50px;top:52px;font-size:84px">BIBLIOTECA</div>
<div class="t y" style="left:50px;top:138px;font-size:84px">DE SETUPS</div>
<div style="position:absolute;left:50px;top:300px;display:flex;align-items:center;gap:18px">
 <b style="font:900 46px 'InterD';color:#0A1640;background:#fff;border-radius:22px;padding:16px 28px;box-shadow:0 18px 40px rgba(0,0,0,.4);transform:rotate(-3deg)">IDEIA</b>
 <span class="t y" style="position:static;font-size:70px">→</span>
 <b style="font:900 46px 'InterD';color:#0A1640;background:#FFD43B;border-radius:22px;padding:16px 28px;box-shadow:0 18px 40px rgba(0,0,0,.4);transform:rotate(2deg)">TESTE</b>
 <span class="t y" style="position:static;font-size:70px">→</span>
 <b style="font:900 46px 'InterD';color:#fff;background:#16A34A;border-radius:22px;padding:16px 28px;box-shadow:0 18px 40px rgba(0,0,0,.4);border:5px solid #fff;transform:rotate(-2deg)">EM USO</b></div>
<img class="av" src="file://__AV2__" style="right:10px;top:150px;height:580px">
"""
def page(body):
    b = body.replace("__AV1__", AV["explicando"]).replace("__AV2__", AV["bracos-cruzados"]).replace("__AV3__", AV["joinha"])
    return f"<html><head><style>{CSS.replace('__INTER__', INTER)}</style></head><body>{b}<div class='logo'><img src='file://{LOGO}'></div></body></html>"
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 1280, "height": 720})
        for i, c in enumerate([C1, C2, C3], 1):
            f = os.path.join(HERE, f"_c{i}.html"); open(f, "w").write(page(c))
            await pg.goto("file://" + f); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(HERE, f"vid3-v3-capa-{i}.jpg"), type="jpeg", quality=92)
            os.remove(f)
        await br.close()
asyncio.run(main())
