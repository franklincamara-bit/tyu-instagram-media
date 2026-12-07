"""VID-24 — Como cadastrar seus erros (produção 07/12/2026, rotina de produção).
Motor render.py (tutorial-narrado-v2) + avatar-guia (vid3.py) + cena 1 introdutória (regra de 03/12, fonte única §1).
Telas reais da conta de teste em src/ (800x600, zoom de página 0,72; rodapé trocado só no print). O formulário Novo Erro foi
preenchido e FECHADO sem salvar; o cartão "Operou fora do horário" na lista é montagem visual no DOM.
Narração: audio/s1..s4.wav (voz Rafael Valente, eleven_v4 via conector Runway, voiceId dX7gRq1dIvLTgUaWpEFn).
Uso: python3 vid24.py  → out/vid24-final.mp4 + out/vid24-previa-720p.mp4
"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vid3 as V
R = V.R
R.AUD = os.path.join(HERE, "audio")
R.OUT = os.path.join(HERE, "out")
R.NEXT_TITLE = "Como registrar um erro no trade"

def load(name):
    im = Image.open(os.path.join(HERE, "src", name + ".jpg")).convert("RGB")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))

NAMES = ["menu", "lista", "form-vazio", "form-nome", "form-desc", "lista-novo"]
def shots():
    return R.Lazy({n: (lambda n=n: dict(img=load(n), dark=False, chrome="browser")) for n in NAMES})

def c(b):
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

# caixas (coordenadas do print 800x600)
CONFIG = (17, 154, 151, 179); GERR = (25, 306, 134, 331)
NOVO = (691, 61, 783, 88); LIST = (205, 106, 770, 575)
CARDS = [(221, 124 + 89 * k, 764, 200 + 89 * k) for k in range(5)]
BADGES = [(229, 171 + 89 * k, 330, 191 + 89 * k) for k in range(5)]
DLG = (205, 180, 595, 420)
NOMEF = (233, 252, 567, 281); DESCF = (234, 314, 566, 356); SALVAR = (515, 368, 567, 396)
NEWCARD = (221, 481, 750, 536)

SCENES = [
    dict(where="Configurações", title="Onde fica", audio="s2.wav", av=dict(side="right", bub=[(4.2, "Do seu jeito")]), beats=[
        dict(t=0.0, shot="menu", hl=[CONFIG, GERR], focus=(0, 130, 360, 350), cap="Ela fica em Configurações › Gerenciar Erros."),
        dict(t=3.4, shot="lista", hl=[LIST], focus=(190, 40, 790, 590), cap="Cada cartão é um erro que você costuma cometer, escrito do seu jeito."),
    ]),
    dict(where="Tipos de Erros", title="Criar um erro", audio="s3.wav", av=dict(side="left", bub=[(3.4, "Nome curto")]), beats=[
        dict(t=0.0, shot="lista", hl=[NOVO], click=c(NOVO), focus=(500, 40, 795, 210), cap="Para criar um, clique em Novo Erro."),
        dict(t=2.5, shot="form-vazio", hl=[NOMEF], focus=DLG, cap="No nome, use poucas palavras que você reconheça na hora,"),
        dict(t=6.6, shot="form-nome", hl=[NOMEF], focus=DLG, cap="como “Operou fora do horário”."),
        dict(t=8.4, shot="form-desc", hl=[DESCF], focus=DLG, cap="Na descrição, diga o que aconteceu de forma objetiva, para não ter dúvida na hora de marcar."),
        dict(t=13.9, shot="form-desc", hl=[SALVAR], click=c(SALVAR), focus=DLG, cap="Salve,"),
        dict(t=14.7, shot="lista-novo", hl=[NEWCARD], focus=(200, 380, 790, 595), cap="e o erro entra na sua lista."),
    ]),
    dict(where="Tipos de Erros", title="O erro virando número", audio="s4.wav", av=dict(side="right", pose="bracos", bub=[(10.4, "4 a 6 erros")]), beats=[
        dict(t=0.0, shot="lista", hl=[BADGES[1]], focus=(205, 200, 560, 300), zmax=2.2, cap="Depois, cada trade marcado com esse erro aparece aqui:"),
        dict(t=3.6, shot="lista", hl=BADGES, focus=(205, 115, 560, 565), cap="quantas vezes aconteceu e quanto custou."),
        dict(t=8.3, shot="lista", hl=[LIST], focus=(190, 40, 790, 590), cap="É o erro virando número."),
        dict(t=10.3, shot="lista", hl=CARDS[:4], focus=(190, 40, 790, 590), cap="Comece com 4 a 6 erros. No próximo vídeo, você marca o erro direto no trade."),
    ]),
]

# ---------------------------------------------------------------- cena 1 (abertura introdutória)
LEAD, TAIL = 0.45, 0.75
INTRO_CAPS = [(0.0, 5.3, "Neste tutorial, você vai conhecer a tela Tipos de Erros e aprender a cadastrar os seus."),
              (5.3, 10.1, "Tipo de erro é o nome que você dá para algo que costuma fazer errado no trade."),
              (10.1, 15.2, "Vamos ver onde essa tela fica, como criar um erro e onde ele aparece depois.")]
CHIPS = [("1 · Onde fica", 10.3), ("2 · Criar um erro", 11.9), ("3 · Onde ele aparece", 13.3)]

def intro_layer(t):
    ov = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    x0, y0, x1, y1 = 150, 150, 1430, 850
    a = R.ease_out(t / 0.6); yo = (1 - a) * 30
    d.rounded_rectangle([x0 + 6, y0 + 10 + yo, x1 + 6, y1 + 10 + yo], radius=40, fill=(15, 23, 42, int(28 * a)))
    d.rounded_rectangle([x0, y0 + yo, x1, y1 + yo], radius=40, fill=(255, 255, 255, int(246 * a)))
    cx = (x0 + x1) / 2; al = int(255 * a)
    d.rounded_rectangle([cx - 150, 250 + yo, cx + 150, 302 + yo], radius=26, fill=R.VIO + (al,))
    d.text((cx, 276 + yo), "TUTORIAL", font=R.font("b", 28), fill=(255, 255, 255, al), anchor="mm")
    d.text((cx, 395 + yo), "Tipos de Erros", font=R.font("d", 104), fill=R.INK + (al,), anchor="mm")
    d.text((cx, 500 + yo), "cadastre os erros que você costuma cometer", font=R.font("m", 46), fill=R.MUTED + (al,), anchor="mm")
    k0 = R.ease((t - (LEAD + 9.9)) / 0.5)
    if k0 > 0:
        d.text((cx, 600), "Neste vídeo:", font=R.font("s", 36), fill=R.INK + (int(255 * k0),), anchor="mm")
    xs = [cx - 560, cx - 195, cx + 170]; ws = [330, 330, 390]
    for (lab, st), bx, bw in zip(CHIPS, xs, ws):
        k = R.ease((t - (LEAD + st)) / 0.4)
        if k <= 0:
            continue
        ka = int(255 * k); yy = 660 + (1 - k) * 14
        d.rounded_rectangle([bx, yy, bx + bw, yy + 76], radius=38, fill=(237, 233, 254, ka))
        d.text((bx + bw / 2, yy + 38), lab, font=R.font("s", 30), fill=R.VIO_D + (ka,), anchor="mm")
    return ov

def intro_dur():
    return LEAD + R.adur(os.path.join(R.AUD, "s1.wav")) + TAIL

def render_intro(path, t_total, total):
    base = R.BG.resize((R.W, R.H), Image.LANCZOS)
    narr = os.path.join(R.AUD, "s1.wav")
    dur = intro_dur(); nfr = int(round(dur * R.FPS))
    sc = dict(where="Comece aqui", title="Tipos de Erros", av=dict(side="right", bub=[(1.8, "Bem-vindo!")]))
    caps = [(LEAD + a, LEAD + b, txt) for a, b, txt in INTRO_CAPS]
    selo = R.SELO; R.SELO = None
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}",
                             "-r", str(R.FPS), "-i", "-", "-i", narr, "-filter_complex",
                             f"[1:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={dur},aresample=48000[a]",
                             "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                             "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{dur}", path], stdin=subprocess.PIPE)
    for i in range(nfr):
        t = i / R.FPS
        fr = Image.alpha_composite(base.convert("RGBA"), intro_layer(t)).convert("RGB")
        fr = R.chrome_ui(fr, sc, {}, 1, total, t, caps, t / t_total)
        proc.stdin.write(fr.tobytes())
    proc.stdin.close(); proc.wait()
    R.SELO = selo
    return dur

def main():
    os.makedirs(R.OUT, exist_ok=True)
    R.BG = R.bg(); R.CURSOR = R.make_cursor()
    SH = shots()
    total = 1 + len(SCENES)
    durs = [intro_dur()] + [0.45 + R.adur(os.path.join(R.AUD, s["audio"])) + 0.75 for s in SCENES]
    t_total = sum(durs)
    only = [] if "join" in sys.argv else ([int(x) for x in sys.argv[1:] if x.isdigit()] or list(range(1, total + 1)))
    if 1 in only:
        print("cena 1", round(render_intro(os.path.join(R.OUT, "v24c1.mp4"), t_total, total), 2), flush=True)
    for i, sc in enumerate(SCENES, start=2):
        if i in only:
            f, d = R.render_scene(i, sc, SH, total, sum(durs[:i - 1]), t_total)
            os.replace(os.path.join(R.OUT, f"c{i}.mp4"), os.path.join(R.OUT, f"v24c{i}.mp4"))
            print("cena", i, round(d, 2), flush=True)
    if "nojoin" in sys.argv:
        return
    sil = os.path.join(R.AUD, "silence.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "1", sil], check=True)
    V.end_card(os.path.join(R.OUT, "v24end.mp4"), sil, secs=4.5)
    lst = os.path.join(R.OUT, "v24list.txt")
    with open(lst, "w") as fh:
        for i in range(1, total + 1):
            fh.write(f"file 'v24c{i}.mp4'\n")
        fh.write("file 'v24end.mp4'\n")
    final = os.path.join(R.OUT, "vid24-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", final], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "30",
                    "-preset", "slow", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                    os.path.join(R.OUT, "vid24-previa-720p.mp4")], check=True)
    print("ok", final)

if __name__ == "__main__":
    main()
