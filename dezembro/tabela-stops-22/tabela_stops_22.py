"""Tabela de bolso: quanto somem 10 stops seguidos (TYU-22, carrossel, publica qua 09/12/2026).
Teste 2 do plano de dezembro (peça de referência feita para enviar). Capa colorida + slides 2 e 3 no padrão E.
Perda acumulada = 1 − (1 − risco)^n, antes de custos:
  1%: 5 → −4,9% · 8 → −7,7% · 10 → −9,6%
  2%: 5 → −9,6% · 8 → −14,9% · 10 → −18,3%
  5%: 5 → −22,6% · 8 → −33,7% · 10 → −40,1%   · voltar de −40,1% pede +67%
Simulação (23/10 e 18/11, 100 trades, 50% de acerto): ≥5 stops seguidos em ~81% das séries.
Uso: python tabela_stops_22.py [pasta_saida]   (precisa de Archivo.ttf, pensativo.png e explicando.png nesta pasta)
"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else D)
OUT.mkdir(exist_ok=True)
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FONT = b64(D / "Archivo.ttf")
LOGO = b64(D.parent.parent / "assets" / "logo.png")
PENS = b64(D / "pensativo.png")
EXPL = b64(D / "explicando.png")

CSS = f"""
@font-face {{ font-family: Archivo; src: url(data:font/ttf;base64,{FONT}); font-weight: 100 900; font-stretch: 62% 125%; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; background:#fff; font-family: Archivo, Inter, sans-serif; color:#0B1533; position:relative; overflow:hidden; }}
.circ {{ position:absolute; border-radius:50%; }}
.logo {{ position:absolute; left:72px; top:58px; width:156px; }}
.logochip {{ position:absolute; left:56px; top:44px; background:#fff; border-radius:999px; padding:14px 22px; box-shadow:0 12px 30px rgba(0,0,0,.25); }}
.logochip img {{ width:150px; display:block; }}
.label {{ position:absolute; left:72px; top:168px; font-weight:800; letter-spacing:5px; font-size:24px; color:#2563EB; }}
.h {{ font-weight:900; font-stretch:72%; line-height:0.98; letter-spacing:-1px; }}
.foot {{ position:absolute; left:72px; bottom:44px; font-size:21px; color:#94A3B8; font-family: Inter; }}
.swipe {{ position:absolute; right:72px; bottom:42px; font-size:22px; color:#2563EB; font-weight:800; font-family: Inter; }}
.card {{ background:#fff; border:2px solid #E2E8F0; border-radius:28px; box-shadow:0 18px 40px rgba(15,23,42,.08); }}
.stamp {{ position:absolute; font-weight:900; font-stretch:90%; letter-spacing:2px; color:#E5484D; border:8px solid #E5484D; border-radius:20px; background:rgba(255,255,255,.96); padding:6px 30px 10px; transform:rotate(-6deg); box-shadow:0 18px 40px rgba(0,0,0,.25); }}
.pillseries {{ position:absolute; font:800 24px Inter; letter-spacing:6px; padding:14px 30px; border-radius:999px; }}
.selo {{ position:absolute; font:700 19px Inter; letter-spacing:1px; color:#64748B; background:#F1F5F9; border:2px solid #E2E8F0; border-radius:999px; padding:8px 18px; }}
"""

def chip(risco, perda, cor, big=False):
    w = 350 if big else 262
    fs = 86 if big else 70
    rot = "rotate(2deg)" if big else "rotate(-1.5deg)"
    return f"""<div style="width:{w}px;background:#fff;border-radius:26px;padding:20px 22px 22px;box-shadow:0 26px 50px rgba(0,0,0,.35);transform:{rot};border:{'6px solid #E5484D' if big else '0'}">
  <div style="font:800 24px Inter;color:#64748B;letter-spacing:2px">RISCO {risco}</div>
  <div style="font:900 {fs}px Archivo;font-stretch:78%;color:{cor};line-height:1;margin-top:6px">{perda}</div>
  <div style="font:600 20px Inter;color:#94A3B8;margin-top:6px">da conta</div></div>"""

S1 = f"""
<div style="position:absolute;inset:0;background:radial-gradient(760px 640px at 95% 4%,rgba(255,212,59,.30),transparent 60%),radial-gradient(900px 800px at 0% 100%,rgba(229,72,77,.32),transparent 60%),linear-gradient(160deg,#2563EB 0%,#1D4ED8 48%,#0B1533 100%)"></div>
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.06) 2px,transparent 2px);background-size:90px 90px"></div>
<div class="logochip"><img src="data:image/png;base64,{LOGO}"></div>
<div class="pillseries" style="left:72px;top:170px;background:#0B1533;color:#FFD43B;box-shadow:0 10px 26px rgba(0,0,0,.3)">TABELA DE BOLSO</div>
<div class="h" style="position:absolute;left:72px;top:250px;font-size:128px;width:980px;color:#fff;text-shadow:0 8px 0 rgba(11,21,51,.35)">
  10 STOPS SEGUIDOS.<br><span style="color:#FFD43B">QUANTO SOBRA?</span>
</div>
<div style="position:absolute;left:72px;top:668px;width:640px;font:500 32px/1.36 Inter;color:#E0E9FF">
  Mesma sequência, três contas diferentes. <b style="color:#fff">Quem decide o tamanho do estrago é o risco por trade.</b>
</div>
<div style="position:absolute;left:56px;top:840px;display:flex;gap:22px;align-items:flex-end;z-index:3">
  {chip("1%", "−9,6%", "#16A34A")}
  {chip("2%", "−18,3%", "#F59E0B")}
</div>
<div style="position:absolute;left:120px;top:1045px;z-index:4">{chip("5%", "−40,1%", "#E5484D", True)}</div>
<img src="data:image/png;base64,{PENS}" style="position:absolute;right:-20px;top:620px;width:340px;z-index:2;filter:drop-shadow(0 30px 40px rgba(0,0,0,.40))">
<div class="stamp" style="left:520px;top:1150px;font-size:40px;z-index:5">DEPENDE SÓ DE VOCÊ</div>
<div class="foot" style="color:#BFD3FF">salve para consultar antes de definir o risco &nbsp;·&nbsp; 1/3</div>
<div class="swipe" style="color:#FFD43B;z-index:6;background:#0B1533;padding:8px 18px;border-radius:999px;right:56px;bottom:34px">deslize →</div>
"""

TAB = [("1%", ["−4,9%", "−7,7%", "−9,6%"]), ("2%", ["−9,6%", "−14,9%", "−18,3%"]), ("5%", ["−22,6%", "−33,7%", "−40,1%"])]
CORES = [["#DCFCE7", "#D1FAE5", "#FEF9C3"], ["#FEF9C3", "#FDE68A", "#FED7AA"], ["#FECACA", "#FCA5A5", "#F87171"]]
TXT = [["#166534", "#166534", "#854D0E"], ["#854D0E", "#92400E", "#9A3412"], ["#991B1B", "#991B1B", "#fff"]]

def tabela():
    head = "".join(f'<div style="text-align:center;font:800 26px Inter;color:#64748B;letter-spacing:1px">{n} stops</div>' for n in (5, 8, 10))
    rows = []
    for i, (r, vals) in enumerate(TAB):
        cells = "".join(f'<div style="background:{CORES[i][j]};border-radius:18px;display:flex;align-items:center;justify-content:center;font:900 60px Archivo;font-stretch:78%;color:{TXT[i][j]}">{v}</div>' for j, v in enumerate(vals))
        rows.append(f'<div style="display:flex;align-items:center;font:900 54px Archivo;font-stretch:80%;color:#0B1533">{r}</div>{cells}')
    return f"""<div style="display:grid;grid-template-columns:150px repeat(3,1fr);grid-template-rows:50px repeat(3,128px);gap:16px">
  <div style="font:700 19px/1.2 Inter;color:#94A3B8;letter-spacing:1px;align-self:end">RISCO POR TRADE</div>{head}{''.join(rows)}</div>"""

S2 = f"""
<div class="circ" style="width:820px;height:820px;left:-400px;top:-420px;background:#EFF5FF"></div>
<div class="circ" style="width:760px;height:760px;right:-430px;bottom:-360px;background:#FFF1F1"></div>
<img class="logo" src="data:image/png;base64,{LOGO}">
<div class="label">A TABELA</div>
<div class="h" style="position:absolute;left:72px;top:212px;font-size:96px;width:940px">
  Quanto da conta some<br><span style="color:#E5484D">na sequência de stops</span>
</div>
<div class="card" style="position:absolute;left:72px;top:450px;width:936px;padding:34px 34px 36px">{tabela()}</div>
<div style="position:absolute;left:72px;top:1060px;width:936px;font:500 27px/1.42 Inter;color:#475569">
  Perda composta: cada stop leva o risco <b style="color:#0B1533">do que sobrou</b> da conta. Por isso 10 × 5% não dá 50%, dá <b style="color:#E5484D">40,1%</b>.
</div>
<div class="selo" style="left:72px;top:1200px">Cálculo próprio · antes de custos</div>
<div class="foot">tradeyouup.net &nbsp;·&nbsp; 2/3</div><div class="swipe">deslize →</div>
"""

S3 = f"""
<div class="circ" style="width:820px;height:820px;right:-420px;top:-420px;background:#EEFBF3"></div>
<div class="circ" style="width:700px;height:700px;left:-380px;bottom:-330px;background:#EFF5FF"></div>
<img class="logo" src="data:image/png;base64,{LOGO}">
<div class="label">POR QUE OLHAR A SEQUÊNCIA</div>
<div class="h" style="position:absolute;left:72px;top:212px;font-size:78px;width:980px">
  A sequência vem.<br><span style="color:#2563EB">A pergunta é quanto ela leva.</span>
</div>
<div class="card" style="position:absolute;left:72px;top:440px;width:640px;padding:26px 30px">
  <div style="font:900 84px Archivo;font-stretch:78%;color:#2563EB;line-height:1">81%</div>
  <div style="font:600 27px/1.38 Inter;color:#334155;margin-top:8px">Com 50% de acerto, <b>5 stops seguidos</b> aparecem em cerca de 81% das séries de 100 trades.</div>
</div>
<div class="card" style="position:absolute;left:72px;top:700px;width:640px;padding:26px 30px">
  <div style="font:900 84px Archivo;font-stretch:78%;color:#E5484D;line-height:1">+67%</div>
  <div style="font:600 27px/1.38 Inter;color:#334155;margin-top:8px">Depois de perder <b>40,1%</b>, é quanto você precisa ganhar só para voltar ao zero.</div>
</div>
<img src="data:image/png;base64,{EXPL}" style="position:absolute;right:10px;top:470px;width:330px;filter:drop-shadow(0 24px 30px rgba(15,23,42,.25))">
<div style="position:absolute;left:72px;top:990px;width:936px;font:800 40px/1.2 Inter;color:#0B1533">Escolha o risco pela pior sequência<br><span style="color:#2563EB">que você aguenta, não pelo trade da vez.</span></div>
<div style="position:absolute;left:72px;top:1130px;font:600 27px Inter;color:#64748B">Qual linha da tabela é a sua?</div>
<div class="selo" style="left:72px;top:1192px">Simulação própria · 100 trades independentes · antes de custos</div>
<div class="foot">tradeyouup.net &nbsp;·&nbsp; 3/3 &nbsp;·&nbsp; Conteúdo educativo</div>
"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, body in enumerate([S1, S2, S3], 1):
        pg.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / f"tabela-stops-22-0{i}.png"))
    b.close()
print("ok")
