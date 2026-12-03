"""VID-3 v3 — Biblioteca de Setups (produção 03/12/2026, pedido do Franklin).
Foco só na Biblioteca (aba de Gerenciar Setups desde 03/12): guardar, levar para Em uso, compartilhar e importar por código.
Telas reais da conta de teste em src3/ (800x600, zoom de página 0,72; nomes de traders reais e rodapé trocados só no print;
setup fictício "Retorno à Máxima da Sessão" criado, compartilhado, levado para Em uso, importado e APAGADO depois).
Narração: audio3/s1..s6.wav (voz Rafael Valente, eleven_v4 via Runway).
Uso: python3 vid3v3.py  → out/vid3-v3-final.mp4 + out/vid3-v3-previa-720p.mp4
"""
import os, sys, glob, subprocess
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vid3 as V
R = V.R
R.AUD = os.path.join(HERE, "audio3")
R.NEXT_TITLE = "Gerenciar Setups: o setup no registro do trade"

def load(name):
    im = Image.open(os.path.join(HERE, "src3", name + ".jpg")).convert("RGB")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))

NAMES = ["menu", "emuso", "bib-lista", "form-topo", "form-regras", "form-fim", "bib-novo", "share", "share-copiado",
         "levado", "emuso-novo", "import-codigo", "importado", "importado-obs"]
def shots():
    return R.Lazy({n: (lambda n=n: dict(img=load(n), dark=False, chrome="browser")) for n in NAMES})

def c(b):
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

# caixas (coordenadas do print 800x600)
CONFIG = (16, 166, 152, 190); GSET = (24, 226, 134, 266)
TAB_EMUSO = (203, 106, 254, 129); TAB_BIB = (255, 106, 319, 129)
IMPORTAR = (520, 148, 662, 178); NOVO = (668, 148, 768, 178)
CARD1 = (203, 237, 479, 549); CARD2 = (490, 237, 768, 549)
SELO1 = (216, 278, 273, 296); SELO_L = (216, 297, 273, 316)
EMUSO_LIST = (219, 211, 750, 575); NEWITEM = (219, 487, 750, 567)
TITULO = (234, 184, 548, 211); SESS = (234, 322, 548, 426)
CRIT = (234, 298, 548, 354); REGRAS = (234, 389, 548, 461)
LINKS = (234, 231, 548, 286); OBS = (234, 321, 548, 366); SALVAR = (497, 437, 549, 463)
LEVARBTN = (217, 508, 464, 535); LEVARICON = (363, 251, 387, 277); SHAREICON = (388, 251, 413, 277); EDITICON = (413, 251, 438, 277)
CODE = (280, 272, 520, 322); COPIAR = (280, 330, 520, 357)
TOAST = (530, 520, 786, 586); TOAST2 = (530, 548, 786, 586)
FIELD = (279, 292, 521, 320); IMPBTN = (279, 331, 521, 357)
DLG = (217, 118, 585, 481)

SCENES = [
    dict(where="Configurações", title="Onde fica a Biblioteca", audio="s2.wav", av=dict(side="right", bub=[(9.0, "Seus estudos")]), beats=[
        dict(t=0.0, shot="menu", hl=[CONFIG, GSET], focus=(0, 120, 340, 300), cap="Ela fica em Configurações › Gerenciar Setups,"),
        dict(t=1.8, shot="menu", hl=[GSET, TAB_BIB], focus=(0, 60, 560, 300), cap="na aba Biblioteca."),
        dict(t=4.9, shot="emuso", hl=[TAB_EMUSO, EMUSO_LIST], focus=(190, 90, 780, 580), cap="A aba Em uso tem os setups que você opera hoje."),
        dict(t=8.2, shot="bib-lista", hl=[TAB_BIB, CARD1, CARD2], focus=(190, 90, 780, 560), cap="A Biblioteca guarda seus estudos e ideias, com critérios, regras e links."),
        dict(t=13.3, shot="bib-lista", hl=[SELO1], focus=(200, 230, 480, 400), zmax=2.2, cap="O selo Em uso mostra quais você já está operando."),
    ]),
    dict(where="Biblioteca", title="Guardar um setup", audio="s3.wav", av=dict(side="right", bub=[(15.7, "Guardado!")]), beats=[
        dict(t=0.0, shot="bib-lista", hl=[NOVO], focus=(420, 120, 790, 260), cap="Viu um setup num vídeo ou teve uma ideia?"),
        dict(t=2.8, shot="bib-lista", hl=[NOVO], click=c(NOVO), focus=(420, 120, 790, 260), cap="Clique em Novo Setup."),
        dict(t=4.7, shot="form-topo", hl=[TITULO, SESS], focus=DLG, cap="Dê um título e marque as sessões."),
        dict(t=7.1, shot="form-regras", hl=[CRIT, REGRAS], focus=DLG, cap="Escreva os critérios de formação e as regras de entrada e saída."),
        dict(t=11.0, shot="form-fim", hl=[LINKS, OBS], focus=DLG, cap="Dá para guardar o link do vídeo onde você viu e as suas observações."),
        dict(t=14.9, shot="form-fim", hl=[SALVAR], click=c(SALVAR), focus=DLG, cap="Salve,"),
        dict(t=15.7, shot="bib-novo", hl=[CARD1], focus=(195, 225, 560, 560), cap="e ele fica na Biblioteca, mesmo que você ainda não use."),
    ]),
    dict(where="Biblioteca", title="Levar para Em uso", audio="s4.wav", av=None, beats=[
        dict(t=0.0, shot="bib-novo", hl=[LEVARBTN, LEVARICON], focus=(195, 225, 560, 560), cap="Testou e decidiu operar?"),
        dict(t=2.0, shot="bib-novo", hl=[LEVARBTN], click=c(LEVARBTN), focus=(195, 225, 560, 560), cap="Clique em Levar para Em uso."),
        dict(t=4.0, shot="levado", hl=[CARD1, TOAST], focus=(195, 225, 795, 595), cap="Ele passa com tudo o que você escreveu e ganha o selo Em uso."),
        dict(t=7.1, shot="levado", hl=[SELO_L], focus=(200, 240, 480, 420), zmax=2.2, cap="Ele passa com tudo o que você escreveu e ganha o selo Em uso."),
        dict(t=9.0, shot="emuso-novo", hl=[NEWITEM], focus=(195, 380, 780, 590), cap="A partir daí, aparece na aba Em uso e na hora de registrar um trade."),
        dict(t=12.6, shot="levado", hl=[EDITICON], focus=(200, 230, 480, 420), zmax=2.0, cap="E se você editar o setup na Biblioteca, a mudança vale lá também."),
    ]),
    dict(where="Biblioteca", title="Compartilhar com um amigo", audio="s5.wav", av=dict(side="right", bub=[(3.7, "Código!")]), beats=[
        dict(t=0.0, shot="bib-novo", hl=[SHAREICON], focus=(200, 230, 480, 420), zmax=2.2, cap="Quer mandar um setup para um amigo?"),
        dict(t=2.1, shot="bib-novo", hl=[SHAREICON], click=c(SHAREICON), focus=(200, 230, 480, 420), zmax=2.2, cap="Clique em compartilhar."),
        dict(t=3.6, shot="share", hl=[CODE], focus=(250, 190, 550, 410), cap="O app gera um código."),
        dict(t=5.1, shot="share-copiado", hl=[COPIAR], click=c(COPIAR), focus=(250, 190, 550, 410), cap="Copie e envie para ele."),
    ]),
    dict(where="Biblioteca", title="Receber um setup", audio="s6.wav", av=dict(side="left", bub=[(9.9, "Avalie antes")]), beats=[
        dict(t=0.0, shot="bib-lista", hl=[IMPORTAR], focus=(420, 120, 790, 260), cap="Recebeu um código?"),
        dict(t=1.3, shot="bib-lista", hl=[IMPORTAR], click=c(IMPORTAR), focus=(420, 120, 790, 260), cap="Clique em Importar por código,"),
        dict(t=3.4, shot="import-codigo", hl=[FIELD, IMPBTN], click=c(IMPBTN), focus=(250, 210, 550, 390), cap="cole e importe."),
        dict(t=5.0, shot="importado", hl=[CARD1, TOAST], focus=(195, 225, 795, 595), cap="O setup entra na sua Biblioteca,"),
        dict(t=7.1, shot="importado-obs", hl=[OBS], focus=DLG, cap="com o nome de quem enviou nas observações."),
        dict(t=9.8, shot="importado", hl=[CARD1], focus=(195, 225, 560, 560), cap="Ele não vai direto para Em uso: você avalia antes."),
    ]),
]

# ---------------------------------------------------------------- cena 1 (abertura introdutória)
LEAD, TAIL = 0.45, 0.75
INTRO_CAPS = [(0.0, 3.6, "Neste tutorial, você vai conhecer a Biblioteca de Setups:"),
              (3.6, 7.2, "o lugar para guardar todos os setups que aparecem no seu radar."),
              (7.2, 12.4, "Os que você já usa, os que ainda quer testar e os que recebeu de outro trader.")]
CHIPS = [("Os que você já usa", 7.4), ("Os que quer testar", 8.7), ("Os que recebeu de outro trader", 10.2)]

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
    d.text((cx, 395 + yo), "Biblioteca de Setups", font=R.font("d", 104), fill=R.INK + (al,), anchor="mm")
    d.text((cx, 500 + yo), "guarde, use e compartilhe os seus setups", font=R.font("m", 46), fill=R.MUTED + (al,), anchor="mm")
    k0 = R.ease((t - (LEAD + 3.7)) / 0.5)
    if k0 > 0:
        d.text((cx, 600), "Tudo o que aparece no seu radar:", font=R.font("s", 36), fill=R.INK + (int(255 * k0),), anchor="mm")
    xs = [cx - 470, cx - 140, cx + 190]; ws = [300, 300, 420]
    xs = [cx - 545, cx - 220, cx + 105]; ws = [300, 300, 440]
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
    sc = dict(where="Comece aqui", title="Biblioteca de Setups", av=dict(side="right", bub=[(1.8, "Bem-vindo!")]))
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
    R.BG = R.bg(); R.CURSOR = R.make_cursor()
    SH = shots()
    total = 1 + len(SCENES)
    durs = [intro_dur()] + [0.45 + R.adur(os.path.join(R.AUD, s["audio"])) + 0.75 for s in SCENES]
    t_total = sum(durs)
    only = [] if "join" in sys.argv else ([int(x) for x in sys.argv[1:] if x.isdigit()] or list(range(1, total + 1)))
    if 1 in only:
        print("cena 1", round(render_intro(os.path.join(R.OUT, "v3c1.mp4"), t_total, total), 2), flush=True)
    for i, sc in enumerate(SCENES, start=2):
        if i in only:
            f, d = R.render_scene(i, sc, SH, total, sum(durs[:i - 1]), t_total)
            os.replace(os.path.join(R.OUT, f"c{i}.mp4"), os.path.join(R.OUT, f"v3c{i}.mp4"))
            print("cena", i, round(d, 2), flush=True)
    if "nojoin" in sys.argv:
        return
    sil = os.path.join(R.AUD, "silence.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "1", sil], check=True)
    V.end_card(os.path.join(R.OUT, "v3end.mp4"), sil, secs=4.5)
    lst = os.path.join(R.OUT, "v3list.txt")
    with open(lst, "w") as fh:
        for i in range(1, total + 1):
            fh.write(f"file 'v3c{i}.mp4'\n")
        fh.write("file 'v3end.mp4'\n")
    final = os.path.join(R.OUT, "vid3-v3-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", final], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "30",
                    "-preset", "slow", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                    os.path.join(R.OUT, "vid3-v3-previa-720p.mp4")], check=True)
    print("ok", final)

if __name__ == "__main__":
    main()
