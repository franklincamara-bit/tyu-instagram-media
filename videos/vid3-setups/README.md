# VID-3 — Biblioteca de Setups: como cadastrar seus setups (tutorial narrado com quadros, 1:26)
Produzido em 21/11/2026 (rotina de produção). Motor `render.py` (tutorial-narrado-v2, cópia do VID-6) + **avatar-guia em miniatura** (poses oficiais recortadas, entra caminhando, aponta e "fala" por balão) em `vid3.py`. 8 cenas + tela final com o avatar dando joinha.
- Prints 800×600 da conta de teste em 21/11 (Gerenciar Setups, Importar da Biblioteca, Novo Setup preenchido, Novo Trade com a lista de setups e o "+" do cadastro rápido). **Nada salvo e nada importado.** Nomes de traders reais trocados no DOM só para o print (Macro PO3 → "Reversão no Macro", JadeCap → "Varredura na Abertura"; rodapé "Trader Demo"). O card novo na lista é montagem visual no DOM. Prints ficam fora do repo (`src/`).
- Ajustes ao roteiro aprovado, conferidos na tela em 21/11: o "+" do Novo Trade abre um cadastro rápido com **Nome e Descrição** (não só o nome); a lista de Sessões está normal (4 sessões, bug das duplicadas resolvido); a Biblioteca mostra modelos da comunidade (os do topo não citam traders reais).
- Narração Rafael Valente (ElevenLabs eleven_v4, uma geração) em `narr-elevenlabs.mp3`, cortada por pausas em s1..s8.
- Render: `python3 vid3.py all` → `out/vid3-final.mp4` (−16 LUFS). Capas: `python3 capa3.py` (3 opções 1280×720).

## v2 (03/12/2026) — abertura introdutória
Pedido do Franklin (03/12, no chat): tutorial tem que começar de forma introdutória; a abertura antiga ("a partir do 6º trade o setup é obrigatório, Sem Setup conta como quebra de disciplina") não fazia sentido como início.
- Nova cena 1 (17 s) em `intro_v2.py`: cartão "Tutorial · Biblioteca de Setups" → "O que é um setup?" (critérios de formação + regras de entrada e saída) → "Neste vídeo" (1 onde ficam, 2 importar modelo, 3 criar o seu). Avatar-guia (poses oficiais recortadas), balões "Bem-vindo!" e "3 passos".
- Narração nova `abertura-v2.mp3` (voz Rafael Valente, eleven_v4): "Neste tutorial, você vai conhecer a Biblioteca de Setups e aprender a cadastrar os seus. Setup é o tipo de entrada que você aceita fazer, com regras que dá para conferir no gráfico. Vamos ver onde eles ficam, como importar um modelo pronto e como criar o seu."
- O resto é o `vid3-final.mp4` a partir de 10,1667 s (cena 2 em diante), sem mudança. Final `vid3-v2-final.mp4` 1:33, −16 LUFS. Capa: a mesma Capa 3 aprovada.

## v3 (03/12/2026) — foco na Biblioteca de Setups (substitui v1 e v2)
Pedido do Franklin (03/12): o v1 misturava Biblioteca e Gerenciar Setups. Novo vídeo só sobre a Biblioteca; Gerenciar Setups + registro do trade vão para o VID-49.
No mesmo dia o app passou a ter a Biblioteca como ABA de Gerenciar Setups (abas "Em uso" e "Biblioteca"; botões "Levar para Em uso", "Importar por código"). O v3 já mostra a tela nova.
- Telas reais da conta de teste (800x600, zoom de página 0,72) em src3/ (fora do repo): setup fictício "Retorno à Máxima da Sessão" criado, compartilhado (código), levado para Em uso, importado por código e APAGADO no fim. Nomes de traders reais e rodapé trocados só no print.
- Narração por cena em audio3/ (fora do repo): voz Rafael Valente (eleven_v4 via conector Runway, voiceId dX7gRq1dIvLTgUaWpEFn).
- `vid3v3.py`: cena 1 introdutória (cartão + avatar) + 5 cenas no motor render.py + tela final ("Próximo vídeo: Gerenciar Setups: o setup no registro do trade"). Final `vid3-v3-final.mp4` 1:36, −16 LUFS.
- Capas: `capa3v3.py` → vid3-v3-capa-1/2/3.jpg (Seu playbook de setups · Mande seu setup por código · Ideia → Teste → Em uso).
