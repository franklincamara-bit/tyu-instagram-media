"""VID-3 v2 — nova cena 1 (abertura introdutória), pedido do Franklin em 03/12/2026.
A abertura antiga ("a partir do 6º trade o setup é obrigatório / Sem Setup = quebra") sai.
Entra uma introdução: o que é a Biblioteca de Setups, o que é um setup e o que o vídeo mostra.
Narração: abertura-v2.mp3 (Rafael Valente, eleven_v4). O resto do vídeo é o vid3-final.mp4 a partir de 10,1667 s (início da cena 2).
Uso: python3 intro_v2.py   → out/vid3-v2-final.mp4 e out/vid3-v2-previa-720p.mp4
"""
import os, sys, subprocess, math
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vid3 as V
R = V.R

LEAD, TAIL = 0.45, 0.75
NARR = os.path.join(HERE, "abertura-v2.mp3")
CUT = 10.1667            # início da cena 2 no vid3-final.mp4 (ponto de progresso 2 aceso)
PROG_END = 237 / 1920    # trilha de progresso na base no frame do corte
OLD = os.path.join(HERE, "vid3-final.mp4")

# frases (tempo da narração) — medidas pelas pausas do áudio
PH = [(0.00, 0.95, "Neste tutorial, você vai conhecer a Biblioteca de Setups"),
      (1.05, 5.05, "Neste tutorial, você vai conhecer a Biblioteca de Setups e aprender a cadastrar os seus."),
      (5.44, 8.40, "Setup é o tipo de entrada que você aceita fazer,"),
      (8.71, 10.80, "com regras que dá para conferir no gráfico."),
      (11.26, 12.55, "Vamos ver onde eles ficam,"),
      (12.79, 14.40, "como importar um modelo pronto"),
      (14.48, 16.40, "e como criar o seu.")]

def caps():
    out = []
    # junta as duas primeiras numa legenda só
    out.append((LEAD + 0.0, LEAD + 5.2, PH[1][2]))
    for a, b, t in PH[2:]:
        out.append((LEAD + a, LEAD + b + 0.25, t))
    return out

CARD = (150, 150, 1430, 850)

def card_layer(t):
    """Conteúdo central em 3 fases: título → o que é um setup → o que o vídeo mostra."""
    ov = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    x0, y0, x1, y1 = CARD
    a_in = R.ease_out(t / 0.6)
    yo = (1 - a_in) * 30
    d.rounded_rectangle([x0 + 6, y0 + 10 + yo, x1 + 6, y1 + 10 + yo], radius=40, fill=(15, 23, 42, int(28 * a_in)))
    d.rounded_rectangle([x0, y0 + yo, x1, y1 + yo], radius=40, fill=(255, 255, 255, int(246 * a_in)))
    cx = (x0 + x1) / 2
    tA = LEAD + 5.30; tC = LEAD + 11.0
    # fase A: título grande
    aA = a_in * (1 - R.ease((t - tA) / 0.45))
    if aA > 0:
        al = int(255 * aA)
        d.rounded_rectangle([cx - 150, 280 + yo, cx + 150, 332 + yo], radius=26, fill=R.VIO + (al,))
        d.text((cx, 306 + yo), "TUTORIAL", font=R.font("b", 28), fill=(255, 255, 255, al), anchor="mm")
        d.text((cx, 425 + yo), "Biblioteca de Setups", font=R.font("d", 104), fill=R.INK + (al,), anchor="mm")
        d.text((cx, 530 + yo), "como cadastrar e usar os seus setups", font=R.font("m", 46), fill=R.MUTED + (al,), anchor="mm")
        # três ícones-resumo
        for i, lab in enumerate(["Onde ficam", "Importar modelo", "Criar o seu"]):
            bx = cx - 420 + i * 290
            k = R.ease((t - 1.6 - i * 0.25) / 0.4) * aA
            if k > 0:
                d.rounded_rectangle([bx, 620, bx + 250, 690], radius=35, fill=(237, 233, 254, int(255 * k)))
                d.text((bx + 125, 655), lab, font=R.font("s", 30), fill=R.VIO_D + (int(255 * k),), anchor="mm")
    # fase B: o que é um setup
    aB = R.ease((t - tA) / 0.45) * (1 - R.ease((t - tC) / 0.45))
    if aB > 0:
        al = int(255 * aB)
        d.text((x0 + 90, 250), "O que é um setup?", font=R.font("d", 72), fill=R.INK + (al,), anchor="lm")
        d.text((x0 + 90, 345), "O tipo de entrada que você aceita fazer,", font=R.font("m", 44), fill=R.MUTED + (al,), anchor="lm")
        d.text((x0 + 90, 400), "com regras que dá para conferir no gráfico.", font=R.font("m", 44), fill=R.MUTED + (al,), anchor="lm")
        rows = [("Critérios de formação", "o que precisa aparecer no gráfico", LEAD + 8.70),
                ("Regras de entrada e saída", "onde entra, onde fica o stop, onde sai", LEAD + 9.50)]
        for i, (h, s, st) in enumerate(rows):
            k = R.ease((t - st) / 0.4) * aB
            if k <= 0:
                continue
            ry = 480 + i * 145 + (1 - k) * 14
            ka = int(255 * k)
            d.rounded_rectangle([x0 + 90, ry, x1 - 90, ry + 120], radius=26, fill=(248, 250, 252, ka), outline=(226, 232, 240, ka), width=3)
            d.rounded_rectangle([x0 + 90, ry, x0 + 104, ry + 120], radius=7, fill=R.VIO + (ka,))
            d.text((x0 + 140, ry + 42), h, font=R.font("b", 38), fill=R.INK + (ka,), anchor="lm")
            d.text((x0 + 140, ry + 86), s, font=R.font("m", 32), fill=R.MUTED + (ka,), anchor="lm")
    # fase C: neste vídeo
    aC = R.ease((t - tC) / 0.45)
    if aC > 0:
        al = int(255 * aC)
        d.text((x0 + 90, 250), "Neste vídeo", font=R.font("d", 72), fill=R.INK + (al,), anchor="lm")
        items = [("Onde ficam os seus setups", LEAD + 11.26), ("Importar um modelo da Biblioteca", LEAD + 12.79),
                 ("Criar o seu, com critérios e regras", LEAD + 14.48)]
        for i, (txt, st) in enumerate(items):
            k = R.ease((t - st) / 0.4) * aC
            if k <= 0:
                continue
            ry = 350 + i * 145 + (1 - k) * 14
            ka = int(255 * k)
            d.ellipse([x0 + 90, ry, x0 + 190, ry + 100], fill=R.VIO + (ka,))
            d.text((x0 + 140, ry + 50), str(i + 1), font=R.font("b", 52), fill=(255, 255, 255, ka), anchor="mm")
            d.text((x0 + 225, ry + 50), txt, font=R.font("s", 50), fill=R.INK + (ka,), anchor="lm")
    return ov

def render():
    R.BG = R.bg()
    base = R.BG.resize((R.W, R.H), Image.LANCZOS)
    adur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", NARR]))
    dur = LEAD + adur + TAIL
    nfr = int(round(dur * R.FPS))
    sc = dict(where="Comece aqui", title="Biblioteca de Setups",
              av=dict(side="right", bub=[(1.8, "Bem-vindo!"), (LEAD + 11.3, "3 passos")]))
    b = dict()
    cp = caps()
    selo = R.SELO; R.SELO = None
    path = os.path.join(R.OUT, "c1v2.mp4")
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}",
                             "-r", str(R.FPS), "-i", "-", "-i", NARR, "-filter_complex",
                             f"[1:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={dur},aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]",
                             "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                             "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{dur}", path], stdin=subprocess.PIPE)
    for i in range(nfr):
        t = i / R.FPS
        sc["av"]["bub"] = [(1.8, "Bem-vindo!")] if t < LEAD + 11.3 else [(LEAD + 11.3, "3 passos")]
        fr = base.copy().convert("RGBA")
        fr = Image.alpha_composite(fr, card_layer(t)).convert("RGB")
        prog = PROG_END * (t / dur)
        fr = R.chrome_ui(fr, sc, b, 1, 8, t, cp, prog)
        proc.stdin.write(fr.tobytes())
    proc.stdin.close(); proc.wait()
    R.SELO = selo
    return path, dur

def assemble(c1):
    final = os.path.join(R.OUT, "vid3-v2-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c1, "-ss", f"{CUT}", "-i", OLD, "-filter_complex",
                    "[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];"
                    "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];"
                    "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final], check=True)
    prev = os.path.join(R.OUT, "vid3-v2-previa-720p.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "30",
                    "-preset", "slow", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", prev], check=True)
    return final, prev

if __name__ == "__main__":
    c1, d = render()
    print("cena 1 v2", round(d, 2))
    if "nojoin" not in sys.argv:
        print(assemble(c1))
