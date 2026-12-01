# Reel "Com 1:3, acertar 1 em 4 já empata" (TYU-21) — motion design 1080x1920, série A CONTA DO RISCO.
# Base visual: short43.py (padrão Short 81%/60% v2). Tempos das palavras: whisper_words.json (faster-whisper sobre narr.mp3, atempo 1.08).
# Números: acerto mínimo = perda/(ganho+perda); 25x3R − 75x1R = 0R; P(>=10 stops seguidos em 100 trades, 25% acerto) ≈ 79% (200 mil simulações).
# Uso: python3 reel21.py <saida_sem_audio.mp4> [fps]  |  python3 reel21.py stills t1 t2 ...  |  python3 reel21.py info
import os, sys, json, asyncio, subprocess, random

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
INTER = "/usr/share/fonts/opentype/inter"
LOGO = os.path.join(ROOT, "assets", "logo.png")
AVP = os.path.join(ROOT, "assets", "pensativo.png")
TAIL = 3.6
KEY_RED = {"Errar", "stops", "tiram", "−75R.", "perda.", "10", "seguidos", "79%", "aguenta?"}
KEY_GREEN = {"empatar", "ganhos", "+75R.", "Zero.", "fecha.", "sustentar,"}
KEY_BLUE = {"alvo", "mínimo", "50%.", "25%.", "25%"}


def load_words():
    raw = json.load(open(os.path.join(HERE, "whisper_words.json")))
    out, i, n75 = [], 0, 0
    while i < len(raw):
        w, a, b = raw[i]
        if i + 1 < len(raw) and raw[i + 1][0] == "%":
            out.append([w + "%", a, raw[i + 1][2]]); i += 2; continue
        if w == "75R.":
            w = "+75R." if n75 == 0 else "−75R."; n75 += 1
        if w == "acerto," and out and out[-1][0] == "de": w = "acerto,"
        out.append([w, a, b]); i += 1
    return out


def groups(words):
    gs, cur = [], []
    for i, (w, a, b) in enumerate(words):
        cur.append(i)
        end = w.endswith((".", "?", ":")) or (w.endswith(",") and len(cur) >= 4)
        if end or len(cur) >= 6:
            gs.append([cur[0], cur[-1]]); cur = []
    if cur: gs.append([cur[0], cur[-1]])
    return gs


def sequence():
    # 100 trades, 25 ganhos, com uma sequência de exatamente 10 stops nas posições 45..54 (ilustrativa)
    r = random.Random(21)
    while True:
        s = [0] * 100
        wins = set(r.sample([i for i in range(100) if not 44 <= i <= 55], 23)) | {44, 55}
        for i in wins: s[i] = 1
        run = best = 0
        for v in s:
            run = run + 1 if v == 0 else 0; best = max(best, run)
        if best == 10 and sum(s) == 25: return s


HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Black.otf');font-weight:900}
@font-face{font-family:'InterD';src:url('file://__INTER__/InterDisplay-Bold.otf');font-weight:700}
@font-face{font-family:'Inter';src:url('file://__INTER__/Inter-SemiBold.otf');font-weight:600}
@font-face{font-family:'Inter';src:url('file://__INTER__/Inter-Medium.otf');font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#EEF1F7;font-family:'InterD',sans-serif;color:#0B1533}
#bg{position:absolute;inset:-200px;background:
  radial-gradient(900px 900px at 78% 12%,rgba(37,99,235,.16),transparent 62%),
  radial-gradient(800px 800px at 10% 92%,rgba(22,163,74,.08),transparent 60%),
  linear-gradient(180deg,#F7F8FC 0%,#ECEFF6 100%)}
#floor{position:absolute;left:-1200px;width:3480px;top:980px;height:2600px;transform-origin:50% 0;
  background-image:linear-gradient(rgba(11,21,51,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(11,21,51,.07) 2px,transparent 2px);
  background-size:120px 120px;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 18%,#000 55%,transparent 100%)}
#world{position:absolute;inset:0}
.scene{position:absolute;inset:0;opacity:0;visibility:hidden;transform-origin:540px 860px}
#vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(1300px 1700px at 50% 45%,transparent 55%,rgba(11,21,51,.16) 100%)}
#grain{position:absolute;inset:0;width:1080px;height:1920px;mix-blend-mode:overlay;opacity:.10}
#top{position:absolute;left:64px;top:232px;display:flex;align-items:center;gap:18px;opacity:0}
#top .tag{font-family:'Inter';font-weight:600;font-size:26px;letter-spacing:4px;background:rgba(255,255,255,.75);border:2px solid rgba(11,21,51,.08);padding:12px 20px;border-radius:999px;display:flex;align-items:center;gap:12px;box-shadow:0 8px 24px rgba(11,21,51,.06)}
#top .tag i{width:12px;height:12px;border-radius:50%;background:#E5484D;box-shadow:0 0 0 6px rgba(229,72,77,.15)}
#prog{position:absolute;left:64px;top:300px;display:flex;gap:8px;opacity:0}
#prog b{display:block;width:70px;height:6px;border-radius:6px;background:rgba(11,21,51,.10);overflow:hidden}
#prog b i{display:block;height:100%;width:0;background:#0B1533;border-radius:6px}
#note{position:absolute;left:64px;right:64px;top:1246px;font:500 23px 'Inter';color:#7A8499;opacity:0}
#cap{position:absolute;left:60px;width:960px;top:1300px;display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;gap:6px 14px;
  font-family:'InterD';font-weight:900;font-size:68px;line-height:1.12;letter-spacing:-1px}
#cap span{position:relative;display:inline-block;padding:2px 10px;border-radius:16px;color:#0B1533;text-shadow:0 2px 0 rgba(255,255,255,.9),0 0 18px rgba(255,255,255,.9)}
.card{position:absolute;background:rgba(255,255,255,.95);border:2px solid rgba(11,21,51,.06);border-radius:44px;box-shadow:0 40px 90px rgba(11,21,51,.14)}
.hd{font:600 24px 'Inter';letter-spacing:4px;color:#7A8499}
/* A: placar */
#score{left:70px;width:940px;top:400px;height:560px}
#score .hd{position:absolute;left:46px;top:38px}
#marks{position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center;gap:30px}
.mk{width:180px;height:180px;border-radius:40px;display:flex;align-items:center;justify-content:center;opacity:0}
.mk svg{width:110px;height:110px}
.mk.x{background:#FDECEC;border:4px solid #F2A7A9}.mk.c{background:#E7F7EE;border:4px solid #8FD8AE}
#sline{position:absolute;left:0;right:0;top:330px;text-align:center;font:900 64px 'InterD';letter-spacing:-1px}
#sline b{color:#E5484D}#sline i{font-style:normal;color:#16A34A}
#szero{position:absolute;left:0;right:0;top:410px;text-align:center;font:900 120px 'InterD';letter-spacing:-5px;line-height:1;opacity:0}
#bigA{position:absolute;left:70px;width:940px;top:1010px;text-align:center;font:900 96px 'InterD';letter-spacing:-4px;line-height:1;opacity:0}
#bigA em{font-style:normal;color:#16A34A}
/* B: régua + 100 bolinhas */
#rul{left:70px;width:940px;top:370px;height:250px}
#rul .hd{position:absolute;left:46px;top:34px}
.rb{position:absolute;left:46px;height:62px;border-radius:16px;display:flex;align-items:center;padding-left:22px;font:900 40px 'InterD';color:#fff;width:0;overflow:hidden;white-space:nowrap}
#rR{top:80px;background:linear-gradient(90deg,#F2676B,#D93A40)}
#rG{top:156px;background:linear-gradient(90deg,#34C77B,#169A55)}
#dots{left:70px;width:940px;top:650px;height:580px}
#dots .hd{position:absolute;left:46px;top:34px}
#grid{position:absolute;left:46px;top:90px;width:470px;height:470px;display:grid;grid-template-columns:repeat(10,1fr);gap:9px}
#grid i{display:block;border-radius:50%;background:#E3E8F1}
#cnt{position:absolute;right:46px;top:96px;width:360px;text-align:right}
#cnt .k{font:600 22px 'Inter';letter-spacing:3px;color:#7A8499;margin-top:8px}
#cnt .v{font:900 96px 'InterD';letter-spacing:-4px;line-height:1.02}
#cG{color:#16A34A}#cR{color:#E5484D}
#cZ{color:#0B1533;opacity:0}
#zst{position:absolute;right:40px;top:-40px;font:900 70px 'InterD';color:#fff;background:#0B1533;padding:6px 28px 12px;border-radius:18px;transform:rotate(-6deg);box-shadow:0 18px 40px rgba(11,21,51,.35);opacity:0}
/* C: fórmula */
#frm{left:70px;width:940px;top:380px;height:360px}
#frm .hd{position:absolute;left:46px;top:36px}
#ftx{position:absolute;left:46px;right:46px;top:96px;font:900 66px 'InterD';letter-spacing:-2px;line-height:1.12}
#ftx span{padding:0 8px;border-radius:12px}
#tbC{left:70px;width:940px;top:780px;height:470px}
#tbC .hdr{position:absolute;left:46px;right:46px;top:36px;display:flex;justify-content:space-between}
#tbC .hdr span{font:600 24px 'Inter';letter-spacing:4px;color:#7A8499}
.tr{position:absolute;left:46px;width:848px;height:110px;opacity:0;border-radius:26px;display:flex;align-items:center;justify-content:space-between;padding:0 30px}
.tr .p{font:900 68px 'InterD';letter-spacing:-2px}
.tr .bar{position:absolute;left:250px;height:28px;top:41px;border-radius:10px;background:#C9D6F2}
.tr .v{font:900 80px 'InterD';letter-spacing:-3px;color:#2563EB}
/* D: sequência */
#seq{left:70px;width:940px;top:370px;height:760px}
#seq .hd{position:absolute;left:46px;top:34px}
#sgrid{position:absolute;left:46px;top:96px;width:848px;display:grid;grid-template-columns:repeat(20,1fr);gap:8px}
#sgrid i{display:block;height:72px;border-radius:12px;background:#E3E8F1}
#runbox{position:absolute;border:6px solid #0B1533;border-radius:18px;opacity:0}
#runlab{position:absolute;font:900 40px 'InterD';color:#fff;background:#E5484D;padding:6px 18px 10px;border-radius:14px;opacity:0;white-space:nowrap}
#pst{position:absolute;left:46px;top:530px;display:flex;align-items:baseline;gap:22px;opacity:0}
#pst b{font:900 150px 'InterD';letter-spacing:-6px;color:#E5484D;line-height:1}
#pst span{font:700 34px 'InterD';color:#0B1533;line-height:1.15;width:520px}
#ok{position:absolute;left:70px;top:1165px;font:900 58px 'InterD';color:#fff;background:#16A34A;padding:10px 28px 16px;border-radius:20px;transform:rotate(-2deg);opacity:0}
#head{position:absolute;left:70px;width:940px;top:1260px;font:900 104px 'InterD';letter-spacing:-4px;line-height:1;opacity:0}
#head em{font-style:normal;color:#E5484D}
/* E: frase */
#dq{position:absolute;left:70px;width:940px;top:430px;font:900 100px 'InterD';line-height:1.04;letter-spacing:-4px}
#dq span{display:inline-block;opacity:0;margin-right:22px}
#avE{position:absolute;left:660px;top:1000px;width:300px;opacity:0;filter:drop-shadow(0 26px 30px rgba(11,21,51,.25))}
/* F: final */
#F{background:#fff}
#F .logo{position:absolute;left:180px;top:540px;width:720px;height:270px;overflow:hidden}
#F .logo img{width:720px;display:block}
#F .logo .sh{position:absolute;top:-40px;bottom:-40px;width:160px;background:linear-gradient(100deg,transparent,rgba(255,255,255,.85),transparent);transform:skewX(-18deg)}
#F .q{position:absolute;left:90px;width:900px;top:880px;text-align:center;font:900 76px 'InterD';line-height:1.05;letter-spacing:-2px}
#F .u{position:absolute;left:0;width:1080px;top:1150px;text-align:center;font:700 36px 'InterD';color:#2563EB}
#F .d{position:absolute;left:0;width:1080px;top:1206px;text-align:center;font:500 24px 'Inter';color:#8A93A6;line-height:1.5}
</style></head><body>
<div id="bg"></div><div id="floor"></div>
<div id="world">
 <div class="scene" id="A">
  <div class="card" id="score"><div class="hd">A CADA 4 TRADES</div>
   <div id="marks">__MARKS__</div>
   <div id="sline"><b>3 ERROS</b> · <i>1 ACERTO</i></div>
   <div id="szero">= 0R</div></div>
  <div id="bigA">Erra 75%. <em>Empata.</em></div>
 </div>
 <div class="scene" id="B">
  <div class="card" id="rul"><div class="hd">RISCO × ALVO</div><div class="rb" id="rR">RISCO 1R</div><div class="rb" id="rG">ALVO 3R</div></div>
  <div class="card" id="dots"><div class="hd">100 TRADES</div><div id="grid">__GRID__</div>
   <div id="cnt"><div class="k">25 GANHOS × 3R</div><div class="v" id="cG">+0R</div><div class="k">75 STOPS × 1R</div><div class="v" id="cR">−0R</div></div>
   <div id="zst">= 0R</div></div>
 </div>
 <div class="scene" id="C">
  <div class="card" id="frm"><div class="hd">ACERTO MÍNIMO PARA EMPATAR</div>
   <div id="ftx">acerto mínimo =<br><span id="fp">perda</span> ÷ (<span id="fg">ganho</span> + <span id="fp2">perda</span>)</div></div>
  <div class="card" id="tbC"><div class="hdr"><span>RISCO : ALVO</span><span>ACERTO MÍNIMO</span></div>__TROWS__</div>
 </div>
 <div class="scene" id="D">
  <div class="card" id="seq"><div class="hd">UMA SEQUÊNCIA DE 100 TRADES · 25% DE ACERTO</div><div id="sgrid">__SEQ__</div>
   <div id="runbox"></div><div id="runlab">10 STOPS SEGUIDOS</div>
   <div id="pst"><b>79%</b><span>das sequências de 100 trades têm 10 stops seguidos ou mais</span></div></div>
  <div id="ok">A conta fecha. ✓</div>
  <div id="head">A sua cabeça <em>aguenta?</em></div>
 </div>
 <div class="scene" id="E">
  <div id="dq">__DQ__</div>
  <img id="avE" src="file://__AVP__">
 </div>
 <div class="scene" id="F">
  <div class="logo" id="logo"><img src="file://__LOGO__"><div class="sh" id="shine"></div></div>
  <div class="q" id="eq">Calcule o seu acerto mínimo antes de escolher o alvo.</div>
  <div class="u" id="eu">tradeyouup.net</div>
  <div class="d" id="ed">Exemplo ilustrativo · simulação, antes de custos.<br>Conteúdo educativo. Não é recomendação de investimento.</div>
 </div>
</div>
<div id="vig"></div>
<div id="top"><div class="tag"><i></i>A CONTA DO RISCO</div></div>
<div id="prog"><b><i></i></b><b><i></i></b><b><i></i></b><b><i></i></b><b><i></i></b></div>
<div id="note">Exemplo ilustrativo · simulação: 100 trades independentes, risco fixo de 1R, antes de custos</div>
<div id="cap"></div>
<canvas id="grain" width="360" height="640"></canvas>
<script>
const W=__WORDS__, G=__GROUPS__, KR=new Set(__KR__), KG=new Set(__KG__), KB=new Set(__KB__), SEQ=__SEQV__, GRIDW=__GRIDW__;
const SP=W[W.length-1][2]+0.15, END=SP+__TAIL__;
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,k)=>a+(b-a)*k, seg=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eexp=x=>{x=cl(x);return x===1?1:1-Math.pow(2,-10*x)};
const spring=(x,f=1)=>{x=Math.max(0,x);return 1-Math.exp(-7*x)*Math.cos(10*f*x)};
function vis(el,o){el.style.opacity=o;el.style.visibility=o<=0.001?'hidden':'visible'}
function wi(txt,from){for(let i=from||0;i<W.length;i++)if(W[i][0]===txt)return i;throw txt}
const wt=i=>W[i][1];
const iCom=wi('Com'), iO=wi('O'), iSo=wi('Só'), iEs=wi('Escolha'), iP1=wi('1'), iP3=wi('1',iP1+1);
const M={ x1:wt(wi('3')), x4:wt(wi('4')), emp:wt(wi('empatar')), bIn:wt(iCom)-0.15, alvo:wt(wi('alvo')), r3:wt(wi('vezes')), cem:wt(wi('100')),
 g25:wt(wi('25')), g75:wt(wi('+75R.')), s75:wt(wi('75')), r75:wt(wi('−75R.')), zero:wt(wi('Zero.')), cIn:wt(iO)-0.2,
 perda:wt(wi('perda')), ganho:wt(wi('ganho')), perda2:wt(wi('perda.')), t1:wt(iP1), t1v:wt(wi('50%.')), t3:wt(iP3), t3v:wt(wi('25%.')),
 dIn:wt(iSo)-0.2, ten:wt(wi('10')), p79:wt(wi('79%')), fecha:wt(wi('fecha.')), cab:wt(wi('sua')), eIn:wt(iEs)-0.2 };
M.t2=(M.t1v+M.t3)/2;
// grão
const gc=$('grain').getContext('2d'), gimg=gc.createImageData(360,640);
function grain(f){let s=f*7919+1;const d=gimg.data;for(let i=0;i<d.length;i+=4){s=(s*16807)%2147483647;const v=s%255;d[i]=d[i+1]=d[i+2]=v;d[i+3]=255}gc.putImageData(gimg,0,0)}
const HITS=[[M.x4,10],[M.zero,16],[M.t3v,12],[M.ten,14],[M.p79,20],[M.cab,12]];
function shake(t){let x=0,y=0;HITS.forEach(([h,a],j)=>{const d=t-h;if(d>=0&&d<.5){const k=a*Math.exp(-9*d);x+=k*Math.sin(d*90+j);y+=k*Math.cos(d*77+j*2)}});return [x,y]}
// legendas
const capEl=$('cap');let capG=-1,capSpans=[];
function buildCap(gi){capEl.innerHTML='';capSpans=[];const [a,b]=G[gi];for(let i=a;i<=b;i++){const s=document.createElement('span');s.textContent=W[i][0];capEl.appendChild(s);capSpans.push([i,s])}}
const gridEls=[...document.querySelectorAll('#grid i')], seqEls=[...document.querySelectorAll('#sgrid i')];
function stamp(el,t,a,rot){const k=spring((t-a)/.55); el.style.opacity=t>a?1:0; el.style.transform=`rotate(${rot}deg) scale(${t<a?1.7:1.7-.7*Math.min(1.04,k)})`}

window.render=function(t,f){
 grain(Math.floor(f/2));
 const [sx,sy]=shake(t); $('world').style.transform=`translate(${sx}px,${sy}px)`;
 $('bg').style.transform=`translate(${Math.sin(t*.25)*30}px,${Math.cos(t*.2)*24}px) scale(${1.05+.03*Math.sin(t*.15)})`;
 $('floor').style.transform=`perspective(900px) rotateX(74deg) translateY(${(t*60)%120}px)`;
 const topO=seg(t,.1,.45)*(1-seg(t,SP-.2,SP+.1)); vis($('top'),topO); vis($('prog'),topO);
 const sc=[[0,M.bIn],[M.bIn,M.cIn],[M.cIn,M.dIn],[M.dIn,M.eIn],[M.eIn,SP]];
 document.querySelectorAll('#prog b i').forEach((el,i)=>{el.style.width=(seg(t,sc[i][0],sc[i][1])*100)+'%'});
 vis($('note'),seg(t,M.bIn,M.bIn+.4)*(1-seg(t,M.fecha-.5,M.fecha-.2)));
 // ---------- A: placar
 {const A=$('A'), out=seg(t,M.bIn-.25,M.bIn+.1); vis(A,t<M.bIn+.15?1:0);
  A.style.transform=`translateX(${-1300*eio(out)}px)`; A.style.filter=`blur(${Math.sin(Math.PI*out)*14}px)`;
  const k1=spring(t/0.8); $('score').style.transform=`translateY(${(1-Math.min(1,k1))*-160}px)`; $('score').style.opacity=cl(t/.12);
  const marks=[...document.querySelectorAll('.mk')]; const ma=[0.12,M.x1-.05,(M.x1+M.x4)/2-.1,M.x4];
  marks.forEach((m,i)=>{const a=ma[i], k=spring((t-a)/.5); m.style.opacity=cl((t-a)/.08); m.style.transform=`scale(${t<a?.3:Math.min(1.06,.3+.7*k)}) rotate(${(1-Math.min(1,k))*-12}deg)`});
  const zk=spring((t-M.emp)/.6); $('szero').style.opacity=cl((t-M.emp)/.1); $('szero').style.transform=`scale(${t<M.emp?1.5:1.5-.5*Math.min(1.03,zk)})`;
  const bk=eo(seg(t,M.emp+.1,M.emp+.5)); $('bigA').style.opacity=bk; $('bigA').style.transform=`translateY(${(1-bk)*40}px)`;
 }
 // ---------- B: régua + 100 trades
 {const S=$('B'), inK=eexp(seg(t,M.bIn-.1,M.bIn+.35)), out=seg(t,M.cIn-.2,M.cIn+.15); vis(S,(t>M.bIn-.1&&t<M.cIn+.2)?1:0);
  S.style.transform=`translateX(${1300*(1-inK)-1300*eio(out)}px)`; S.style.filter=`blur(${Math.sin(Math.PI*seg(t,M.bIn-.1,M.bIn+.35))*14+Math.sin(Math.PI*out)*14}px)`;
  $('rR').style.width=(230*eio(seg(t,M.alvo-.1,M.alvo+.4)))+'px'; $('rG').style.width=(690*eio(seg(t,M.r3-.1,M.r3+.6)))+'px';
  const dk=eo(seg(t,M.cem-.2,M.cem+.3)); $('dots').style.opacity=dk; $('dots').style.transform=`translateY(${(1-dk)*120}px)`;
  const ng=Math.round(25*eio(seg(t,M.g25,M.g75+.2))), nr=Math.round(75*eio(seg(t,M.s75,M.r75+.3)));
  gridEls.forEach((e,i)=>{const isG=GRIDW[i]===1; let c='#E3E8F1';
   if(isG){const rank=GRIDW.slice(0,i+1).filter(v=>v===1).length; if(rank<=ng)c='#22B464'}
   else{const rank=GRIDW.slice(0,i+1).filter(v=>v===0).length; if(rank<=nr)c='#E5484D'}
   e.style.background=c;});
  $('cG').textContent='+'+(3*ng)+'R'; $('cR').textContent='−'+nr+'R';
  stamp($('zst'),t,M.zero,-6);
 }
 // ---------- C: fórmula + tabela
 {const S=$('C'), inK=eexp(seg(t,M.cIn-.1,M.cIn+.35)), out=seg(t,M.dIn-.2,M.dIn+.15); vis(S,(t>M.cIn-.1&&t<M.dIn+.2)?1:0);
  S.style.transform=`translateY(${(1-inK)*1400-eio(out)*1600}px)`; S.style.filter=`blur(${Math.sin(Math.PI*seg(t,M.cIn-.1,M.cIn+.35))*12+Math.sin(Math.PI*out)*14}px)`;
  [['fp',M.perda,'#FDECEC','#E5484D'],['fg',M.ganho,'#E7F7EE','#16A34A'],['fp2',M.perda2,'#FDECEC','#E5484D']].forEach(([id,a,bg,c])=>{const on=t>a; $(id).style.background=on?bg:'transparent'; $(id).style.color=on?c:'#0B1533'});
  const tk=eo(seg(t,M.perda2,M.perda2+.4)); $('tbC').style.opacity=tk; $('tbC').style.transform=`translateY(${(1-tk)*100}px)`;
  [[0,M.t1,M.t1v,50],[1,M.t2,M.t2+.2,33],[2,M.t3,M.t3v,25]].forEach(([i,a,b,v])=>{const r=$('tr'+i), k=eo(seg(t,a-.05,a+.3)); r.style.opacity=k; r.style.transform=`translateX(${(1-k)*-60}px)`;
   const vk=eio(seg(t,b-.15,b+.35)); r.querySelector('.v').textContent=Math.round(lerp(0,v,vk))+'%'; r.querySelector('.bar').style.width=(v*4*vk)+'px';
   const hl=(i===2&&t>M.t3v); r.style.background=hl?'#EEF4FF':'transparent'; r.style.boxShadow=hl?'inset 0 0 0 4px #2563EB':'none';
   r.querySelector('.v').style.transform=`scale(${hl?1+0.15*Math.exp(-5*(t-M.t3v)):1})`;});
 }
 // ---------- D: sequência de stops
 {const S=$('D'), inK=eexp(seg(t,M.dIn-.1,M.dIn+.35)), out=seg(t,M.eIn-.2,M.eIn+.15); vis(S,(t>M.dIn-.1&&t<M.eIn+.2)?1:0);
  S.style.transform=`translateY(${(1-inK)*1500}px)`; S.style.opacity=(t>M.dIn-.1&&t<M.eIn+.2)?1-eo(out):0;
  const n=Math.round(100*eio(seg(t,M.dIn+.2,M.ten-.1)));
  seqEls.forEach((e,i)=>{let c='#E3E8F1'; if(i<n)c=SEQ[i]?'#22B464':'#F2A7A9'; const inRun=(i>=45&&i<=54); if(inRun&&t>M.ten)c='#E5484D'; e.style.background=c;
   e.style.transform=(inRun&&t>M.ten)?`scale(${1+0.12*Math.exp(-4*(t-M.ten-(i-45)*0.04))})`:'none'});
  const a=seqEls[45].getBoundingClientRect(), b=seqEls[54].getBoundingClientRect(), p=$('seq').getBoundingClientRect(), sc2=p.width/940;
  const rb=$('runbox'); rb.style.left=((a.left-p.left)/sc2-10)+'px'; rb.style.top=((a.top-p.top)/sc2-10)+'px'; rb.style.width=((b.right-a.left)/sc2+20)+'px'; rb.style.height=((a.bottom-a.top)/sc2+20)+'px';
  rb.style.opacity=seg(t,M.ten,M.ten+.2);
  const rl=$('runlab'); rl.style.left=((a.left-p.left)/sc2-10)+'px'; rl.style.top=((a.bottom-p.top)/sc2+22)+'px'; stamp(rl,t,M.ten+.25,-3);
  const pk=spring((t-M.p79)/.6); $('pst').style.opacity=cl((t-M.p79)/.1); $('pst').style.transform=`scale(${t<M.p79?1.4:1.4-.4*Math.min(1.03,pk)})`; $('pst').style.transformOrigin='0 50%';
  stamp($('ok'),t,M.fecha-.2,-2);
  const hk=eo(seg(t,M.cab-.1,M.cab+.35)); $('head').style.opacity=hk; $('head').style.transform=`translateY(${(1-hk)*60}px)`;
 }
 // ---------- E: frase final
 {const S=$('E'), inK=eexp(seg(t,M.eIn-.1,M.eIn+.35)), out=seg(t,SP-.12,SP+.15); vis(S,(t>M.eIn-.1&&t<SP+.2)?1:0);
  S.style.transform=`translateY(${(1-inK)*1500}px) scale(${1+.04*seg(t,M.eIn,SP)})`; S.style.opacity=(t>M.eIn-.1&&t<SP+.2)?1-out:0;
  const ak=spring((t-M.eIn-.2)/.9); $('avE').style.opacity=seg(t,M.eIn+.2,M.eIn+.4); $('avE').style.transform=`translateY(${(1-Math.min(1,ak))*200}px)`;
  [...$('dq').children].forEach((s,i)=>{const a=wt(iEs+i)-.05, k=spring((t-a)/0.6);s.style.opacity=cl((t-a)/.08);s.style.transform=`translateY(${(1-Math.min(1,k))*50}px)`});
 }
 // ---------- F: final
 {const S=$('F'), k=seg(t,SP-.05,SP+.35); vis(S,t>SP-.06?eo(k):0);
  const lk=spring((t-SP-.05)/0.9); $('logo').style.transform=`scale(${t<SP?0.8:0.8+.2*Math.min(1.02,lk)})`; $('logo').style.opacity=seg(t,SP,SP+.25);
  $('shine').style.left=(-200+1100*eio(seg(t,SP+.6,SP+1.5)))+'px';
  [['eq',SP+.5],['eu',SP+.85],['ed',SP+1.0]].forEach(([id,a])=>{const kk=eo(seg(t,a,a+.45));$(id).style.opacity=kk;$(id).style.transform=`translateY(${(1-kk)*30}px)`});}
 // ---------- legendas (somem na frase final e quando a manchete D aparece)
 let gi=-1; for(let i=0;i<G.length;i++){const s=wt(G[i][0])-0.12; const e=(i+1<G.length)?wt(G[i+1][0])-0.12:SP+0.05; if(t>=s&&t<e)gi=i}
 if(gi>=0&&G[gi][0]>=iEs)gi=-1;
 if(gi>=0&&t>M.cab-.15&&t<M.eIn+.2)gi=-1;
 if(gi!==capG){capG=gi; if(gi>=0)buildCap(gi); else capEl.innerHTML=''}
 if(gi>=0){const gs=wt(G[gi][0])-0.12, gk=eo(seg(t,gs,gs+.18)); capEl.style.opacity=gk; capEl.style.transform=`translateY(${(1-gk)*24}px)`;
  capSpans.forEach(([i,s])=>{const w=W[i], on=t>=w[1]-0.04, act=on&&(i+1>G[gi][1]||t<W[i+1][1]-0.04);
   s.style.opacity=on?1:.22; const c=KR.has(w[0])?'#E5484D':KG.has(w[0])?'#16A34A':KB.has(w[0])?'#2563EB':null;
   if(act){const pk=spring((t-w[1]+0.04)/0.45); s.style.background=c||'#0B1533'; s.style.color='#fff'; s.style.textShadow='none';
    s.style.transform=`scale(${1+.08*Math.max(0,1-(t-w[1])/0.35)}) translateY(${-4*Math.min(1,pk)}px)`; s.style.boxShadow='0 10px 24px rgba(11,21,51,.22)';}
   else{s.style.background='transparent'; s.style.color=c||'#0B1533'; s.style.textShadow=''; s.style.transform='none'; s.style.boxShadow='none';}});}
 else capEl.style.opacity=0;
};
</script></body></html>"""

XSVG = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="#E5484D" stroke-width="3.6" stroke-linecap="round"/></svg>'
CSVG = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#16A34A" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def build():
    words = load_words()
    gs = groups(words)
    marks = "".join('<div class="mk x">%s</div>' % XSVG for _ in range(3)) + '<div class="mk c">%s</div>' % CSVG
    r = random.Random(7); gw = [1] * 25 + [0] * 75; r.shuffle(gw)
    grid = "<i></i>" * 100
    trows = "".join('<div class="tr" id="tr%d" style="top:%dpx"><div class="p">%s</div><div class="bar"></div><div class="v">0%%</div></div>' % (i, 96 + i * 122, p)
                    for i, p in enumerate(["1 : 1", "1 : 2", "1 : 3"]))
    seq = sequence()
    dq_words = [w for w, a, b in words[[w for w, a, b in words].index("Escolha"):]]
    color = {"sustentar,": "#16A34A", "planilha.": "#E5484D"}
    dq = "".join('<span%s>%s</span>' % (' style="color:%s"' % color[w] if w in color else "", w) for w in dq_words)
    rep = {"__INTER__": INTER, "__LOGO__": LOGO, "__AVP__": AVP, "__MARKS__": marks, "__GRID__": grid, "__TROWS__": trows,
           "__SEQ__": "<i></i>" * 100, "__DQ__": dq, "__SEQV__": json.dumps(seq), "__GRIDW__": json.dumps(gw),
           "__WORDS__": json.dumps(words, ensure_ascii=False), "__GROUPS__": json.dumps(gs),
           "__KR__": json.dumps(sorted(KEY_RED), ensure_ascii=False), "__KG__": json.dumps(sorted(KEY_GREEN), ensure_ascii=False),
           "__KB__": json.dumps(sorted(KEY_BLUE), ensure_ascii=False), "__TAIL__": str(TAIL)}
    h = HTML
    for k, v in rep.items():
        h = h.replace(k, v)
    return h, words[-1][2] + 0.15 + TAIL


async def render(out, fps, stills=None):
    from playwright.async_api import async_playwright
    html, end = build()
    hp = os.path.join(HERE, "reel21.html"); open(hp, "w").write(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--enable-gpu-rasterization", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://" + hp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        if stills:
            os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
            for t in stills:
                await pg.evaluate("render(%f,%d)" % (t, int(t * fps)))
                await pg.screenshot(path=os.path.join(HERE, "stills", "st_%05.2f.jpg" % t), type="jpeg", quality=80)
            print("errors:", errs); await b.close(); return
        ff = subprocess.Popen(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(int(round(end * fps))):
            await pg.evaluate("render(%f,%d)" % (f / fps, f))
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=93))
        print("errors:", errs); await b.close()
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        asyncio.run(render(None, 60, [float(x) for x in sys.argv[2:]]))
    elif sys.argv[1] == "info":
        _, end = build(); print(end)
    else:
        fps = int(sys.argv[2]) if len(sys.argv) > 2 else 60
        asyncio.run(render(sys.argv[1], fps))
        print("ok", sys.argv[1])
