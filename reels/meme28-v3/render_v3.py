#!/usr/bin/env python3
"""TYU-28 v3 — "Hoje eu respeito o stop", filme mudo (Reel 1080x1920, 24 fps).

Montagem: cartelas (cards/*.png, geradas por render_cartelas.js) intercaladas com
as 4 cenas animadas (assets/clips/v*.mp4). Cenas em P&B quente; cartelas mantêm o
amarelo da marca. Por cima de tudo: grão, cintilação, tremor de projetor, vinheta,
poeira e riscos de película. Íris fechando no rosto no fim da cena D.
Uso: python3 render_v3.py  (gera meme28-v3-final.mp4 e a prévia 720p)
"""
import os, subprocess, numpy as np

D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 24
TMP = os.path.join(D, "_tmp"); os.makedirs(TMP, exist_ok=True)

def run(cmd):
    subprocess.run(cmd, check=True)

GRADE = ("scale=1080:1920:flags=lanczos,hue=s=0,"
         "colorchannelmixer=rr=1.0:gg=0.94:bb=0.82,eq=contrast=1.22:brightness=-0.02:gamma=0.95")

# (tipo, fonte, inicio, fim, velocidade, duração para cartela)
SEG = [
    ("card", "titulo", 1.6),
    ("card", "c1", 1.0),
    ("hold", "vA", 0.0, 0.8),            # pose da continência segurada (filme mudo)
    ("clip", "vA", 1.6, 5.0, 1.15),
    ("card", "c2", 1.0),
    ("clip", "vB", 0.0, 3.6, 1.15),
    ("card", "c3", 1.3),
    ("clip", "vC", 0.0, 5.0, 1.2),
    ("card", "c4", 0.8),
    ("clip", "vD", 0.0, 4.3, 1.0, "iris"),
    ("card", "c5", 1.5),
    ("card", "fim", 2.2),
]

parts, t = [], 0.0
for i, s in enumerate(SEG):
    out = os.path.join(TMP, f"s{i:02d}.mp4")
    if s[0] == "card":
        dur = s[2]
        run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur}",
             "-i", os.path.join(D, "cards", s[1] + ".png"),
             "-vf", "format=yuv420p", "-r", str(FPS), "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", out])
    elif s[0] == "hold":
        dur = s[3]
        run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{s[2]}", "-i", os.path.join(D, "assets/clips", s[1] + ".mp4"),
             "-frames:v", "1", os.path.join(TMP, "hold.png")])
        run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur}",
             "-i", os.path.join(TMP, "hold.png"), "-vf", GRADE + ",format=yuv420p", "-r", str(FPS),
             "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", out])
    else:
        a, b, sp = s[2], s[3], s[4]
        dur = (b - a) / sp
        vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps={FPS}," + GRADE
        if len(s) > 5 and s[5] == "iris":
            # íris fecha nos últimos 0,7 s, centrada no rosto (x≈0,58, y≈0,36)
            T0 = dur - 0.7
            cx, cy, R0 = int(W * 0.58), int(H * 0.36), 1500
            r = f"if(lt(T,{T0}),{R0},{R0}*max(0,1-(T-{T0})/0.7))"
            vf += (f",format=gray,geq=lum='if(lt(hypot(X-{cx},Y-{cy}),{r}),lum(X,Y),0)'")
        vf += ",format=yuv420p"
        run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(D, "assets/clips", s[1] + ".mp4"),
             "-vf", vf, "-an", "-r", str(FPS), "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", out])
    parts.append(out); print(f"{t:6.2f}–{t+dur:6.2f}  {s[0]:4s} {s[1]}"); t += dur

TOTAL = t
lst = os.path.join(TMP, "list.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
base = os.path.join(TMP, "base.mp4")
run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])

# camada de poeira/riscos (cinza, fundo preto) — somada em "lighten"/"darken" mista
rng = np.random.default_rng(28)
nfr = int(round(TOTAL * FPS))
dust = os.path.join(TMP, "dust.mp4")
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray",
                      "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                      "-pix_fmt", "yuv420p", "-preset", "veryfast", dust], stdin=subprocess.PIPE)
yy, xx = np.mgrid[0:H, 0:W]
scratch_x = rng.integers(80, W - 80)
for f in range(nfr):
    fr = np.full((H, W), 128, np.uint8)            # 128 = neutro (blend "overlay")
    if rng.random() < 0.55:                          # risco vertical que deriva
        scratch_x = int(np.clip(scratch_x + rng.integers(-25, 26), 40, W - 40))
        fr[:, scratch_x:scratch_x + 2] = 200 if rng.random() < 0.6 else 40
    for _ in range(rng.integers(0, 5)):              # partículas de poeira
        x, y, r = rng.integers(0, W), rng.integers(0, H), rng.integers(2, 9)
        m = (xx - x) ** 2 + ((yy - y) * 1.3) ** 2 < r * r
        fr[m] = 20 if rng.random() < 0.7 else 230
    if rng.random() < 0.08:                          # fio de cabelo
        x0, y0 = rng.integers(0, W), rng.integers(0, H)
        ang = rng.random() * np.pi
        for k in range(120):
            xk = int(x0 + k * np.cos(ang) + 8 * np.sin(k / 9)); yk = int(y0 + k * np.sin(ang))
            if 0 <= xk < W - 2 and 0 <= yk < H - 2: fr[yk:yk + 2, xk:xk + 2] = 30
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()

# tratamento de película: tremor (gate weave), cintilação, grão, vinheta, poeira
film = os.path.join(TMP, "film.mp4")
fc = (
    "[0:v]crop=w=iw-24:h=ih-24:x='12+4*sin(t*11.3)+3*sin(t*23.7)':y='12+5*sin(t*9.1)+2*sin(t*31.9)',"
    "scale=1080:1920,"
    "eq=brightness='0.035*sin(t*47)+0.02*sin(t*13)':eval=frame,"
    "noise=alls=16:allf=t,vignette=angle=PI/4.2[v];"
    "[1:v]format=yuv420p[d];[v][d]blend=all_mode=overlay:all_opacity=0.85,format=yuv420p[o]"
)
run(["ffmpeg", "-loglevel", "error", "-y", "-i", base, "-i", dust, "-filter_complex", fc, "-map", "[o]",
     "-r", str(FPS), "-c:v", "libx264", "-b:v", "9M", "-maxrate", "12M", "-bufsize", "18M", "-preset", "slow", "-pix_fmt", "yuv420p", film])

# áudio: piano (fade no fim) + projetor bem baixo, normalizado a -14 LUFS
af = (f"[0:a]atrim=0:{TOTAL},afade=t=out:st={TOTAL-1.0}:d=1.0,volume=1.0[m];"
      f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{TOTAL},afade=t=in:d=0.3,afade=t=out:st={TOTAL-0.6}:d=0.6,volume=0.16[p];"
      "[m][p]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
final = os.path.join(D, "meme28-v3-final.mp4")
run(["ffmpeg", "-loglevel", "error", "-y", "-i", film,
     "-i", os.path.join(D, "assets/piano-filme-mudo.mp3"), "-i", os.path.join(D, "assets/projetor.mp3"),
     "-filter_complex", af.replace("[0:a]", "[1:a]", 1).replace("[1:a]aloop", "[2:a]aloop"),
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-movflags", "+faststart", "-shortest", final])
prev = os.path.join(D, "meme28-v3-previa-720p.mp4")
run(["ffmpeg", "-loglevel", "error", "-y", "-i", final, "-vf", "scale=720:1280", "-c:v", "libx264",
     "-b:v", "4M", "-maxrate", "5M", "-bufsize", "8M", "-preset", "slow", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev])
not_small = os.path.join(D, "meme28-v3-previa-notion.mp4")
run(["ffmpeg", "-loglevel", "error", "-y", "-i", final, "-vf", "scale=540:960", "-c:v", "libx264", "-b:v", "1.4M", "-maxrate", "1.6M", "-bufsize", "3M", "-preset", "slow", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", not_small])
print(f"TOTAL {TOTAL:.2f}s ->", final)
