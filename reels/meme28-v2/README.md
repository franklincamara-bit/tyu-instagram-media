# TYU-28 v2 — "Hoje eu respeito o stop" (Reel animado, 19 s)

Refeito em 08/12/2026 pelo pedido do Franklin (30/11): personagem animado operando, se irritando, com humor e trilha.

- Quadros-chave (personagem oficial, `keyframes/`): Runway nano-banana-2.1 com `Avatar/Oficial/tyu-avatar-mesa-notebook.png` e `tyu-avatar-oficial.png` como referência.
- 3 planos animados (Runway kling-4-flash, imagem→vídeo, 720p): calmo 5 s · irritado 6 s · derrota cômica 5 s.
- Trilha instrumental cartoon (Runway eleven-music-v2.5, 20 s) + efeitos (carimbo, cliques, suspiro; Runway sound-effects) + "pops" sintetizados. −14 LUFS.
- Textos: `overlay.html` (renderAt(t), fundo transparente) → `python3 render_alpha.py overlay.html 19.0 overlay.mov`; montagem e mix com ffmpeg (base = planos escalados para 1080x1920; tela final na própria camada).
- Capa: `capa.html` (fundo = quadro-chave 2) → `meme28-v2-capa.jpg` 1080x1920.
- Sem voz. Números só como custo em R com selo "Exemplo ilustrativo · conta demo"; monitores abstratos, sem ativo/preço.
