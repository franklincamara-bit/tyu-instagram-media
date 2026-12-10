# TYU-28 v3 — "Hoje eu respeito o stop", um filme mudo (Reel, 24,75 s)

Refeito em 11/12/2026. Feedback da v2 (10/12): banners na frente do personagem o tempo todo. Solução estrutural: estética de **filme mudo** — o texto vive só em cartelas próprias entre as cenas; nas cenas o personagem ocupa a tela inteira, sem nada por cima.

- Quadros-chave (`keyframes/k1–k4`): personagem oficial a partir do quadro da v2 como referência (Runway nano-banana-3, 9:16).
- 4 cenas animadas (`assets/clips/vA–vD`, Runway kling-4-flash, imagem→vídeo, 5 s, 720p): promessa e continência ao post-it "RESPEITAR O STOP" · choque com o primeiro stop · "só mais um" frenético (amassa o post-it) · rendição com bandeira branca.
- Cartelas (`cartelas.html` → `node render_cartelas.js` → `cards/`): Limelight + Playfair Display (fontsource), moldura art déco; amarelo da marca só em "3 MINUTOS" e no fim.
- Trilha: piano honky-tonk de filme mudo (Runway eleven-music-v2.5, instrumental) + projetor antigo em loop baixo. −14 LUFS.
- Montagem e película: `python3 render_v3.py` (cenas em P&B quente, pose segurada, aceleração leve de filme mudo, íris fechando no rosto, grão, cintilação, tremor, vinheta, poeira e riscos). Sem voz, sem números de resultado, sem ativo/preço.
- Capa: `capa.html` → `node render_capa.js` → `meme28-v3-capa.jpg` (1080x1920, padrão ousado azul + faixa vermelha).
- Saídas: `meme28-v3-final.mp4` (1080x1920, 24 fps, ~29 MB), `meme28-v3-previa-720p.mp4`, `meme28-v3-previa-notion.mp4`.
