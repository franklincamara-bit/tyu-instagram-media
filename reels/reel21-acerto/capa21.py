# Capa do Reel TYU-21 "Com 1:3, acertar 1 em 4 já empata" (1080x1920) no padrão "capa ousada" (04/11/2026),
# como proposta no script aprovado: azul royal -> marinho, placar 3D 3 ✗ · 1 ✓, título branco + amarelo, faixa amarela inclinada,
# avatar oficial "pensativo" com luz de recorte, logo no selo branco, faixa de baixo calma. Base: reels/short43-ladeira/capa43.py.
# Uso: python3 capa21.py -> reel21-capa.jpg
import os, asyncio
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
INTER = "/usr/share/fonts/opentype/inter"
LOGO = os.path.join(ROOT, "assets", "logo.png")
AV = os.path.join(ROOT, "assets", "pensativo.png")

CSS = """
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Black.otf');font-weight:900}
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Bold.otf');font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;font-family:'InterD'}
.bg{position:absolute;inset:0;background:radial-gradient(900px 1000px at 50% 38%,#2F6BFF,#0B3BC4 45%,#071A5C 100%)}
.rays{position:absolute;left:-600px;top:-300px;width:2400px;height:2400px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.07) 0 6deg,transparent 6deg 14deg);
  -webkit-mask-image:radial-gradient(circle at 50% 50%,#000 10%,transparent 60%)}
.t{position:absolute;left:0;right:0;text-align:center;font-weight:900;text-transform:uppercase;line-height:.92;letter-spacing:-6px;
  -webkit-text-stroke:12px #0A1640;paint-order:stroke fill;text-shadow:0 7px 0 #0A1640,0 14px 0 #0A1640,0 21px 0 rgba(10,22,64,.85),0 34px 44px rgba(0,0,0,.45)}
.w{color:#fff}.y{color:#FFD43B}
.marks{position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:26px}
.mk{width:200px;height:200px;border-radius:44px;display:flex;align-items:center;justify-content:center;border:8px solid #fff;
  box-shadow:0 14px 0 #0A1640,0 30px 50px rgba(0,0,0,.45)}
.mk svg{width:130px;height:130px}
.x{background:linear-gradient(180deg,#F04C52,#C8262D)}.c{background:linear-gradient(180deg,#34C77B,#12893F)}
.band{position:absolute;left:0;right:0;top:920px;text-align:center}
.band b{display:inline-block;font:900 76px 'InterD';color:#0A1640;background:#FFD43B;padding:14px 46px 22px;border-radius:22px;letter-spacing:-1px;transform:rotate(-3deg);
  border:6px solid #fff;box-shadow:0 22px 50px rgba(0,0,0,.4)}
.av{position:absolute;left:290px;top:1080px;width:500px;filter:drop-shadow(0 0 3px rgba(255,255,255,.9)) drop-shadow(0 0 26px rgba(120,190,255,.8)) drop-shadow(0 40px 50px rgba(0,0,0,.45))}
.calm{position:absolute;left:0;right:0;top:1500px;bottom:0;background:linear-gradient(180deg,transparent,rgba(5,12,40,.75) 40%)}
.logo{position:absolute;left:0;right:0;top:1640px;text-align:center}
.logo span{display:inline-block;background:#fff;border-radius:999px;padding:20px 40px;box-shadow:0 20px 50px rgba(0,0,0,.3)}
.logo img{width:290px;display:block}
"""
X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="#fff" stroke-width="3.8" stroke-linecap="round"/></svg>'
C = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#fff" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BODY = """<div class="bg"></div><div class="rays"></div>
<div class="t w" style="top:190px;font-size:190px">ERRA 75%.</div>
<div class="t y" style="top:390px;font-size:190px">EMPATA.</div>
<div class="marks"><div class="mk x">%X%</div><div class="mk x">%X%</div><div class="mk x">%X%</div><div class="mk c">%C%</div></div>
<div class="band"><b>E AGUENTA 10 STOPS?</b></div>
<img class="av" src="file://__AV__">
<div class="calm"></div><div class="logo"><span><img src="file://__LOGO__"></span></div>"""


async def main():
    h = "<!doctype html><html><head><meta charset='utf-8'><style>" + CSS + "</style></head><body>" + BODY.replace("%X%", X).replace("%C%", C) + "</body></html>"
    for k, v in {"__INTER__": INTER, "__LOGO__": LOGO, "__AV__": AV}.items():
        h = h.replace(k, v)
    hp = os.path.join(HERE, "capa21.html"); open(hp, "w").write(h)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + hp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=os.path.join(HERE, "reel21-capa.jpg"), type="jpeg", quality=92)
        await b.close()
    os.remove(hp)

asyncio.run(main())
