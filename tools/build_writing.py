# -*- coding: utf-8 -*-
"""產生 writing.html：PET B1 Writing 練習（Part 1 email ＋ Part 2 article/story）。

  python tools/build_writing.py

排版照官方題本：Part 1 有 EMAIL 框（From / Subject）＋左邊手寫筆記；
Part 2 是「Articles wanted!」公告框或故事首句。作答區做成稿紙樣式，
記錄與 exam.html 共用同一本紀錄（localStorage: pet_exam_log_v2）。
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
VER_SNIPPET = "<script>(function(){try{var K='pet_ver';fetch('ver.txt?x='+Date.now(),{cache:'no-store'}).then(function(r){return r.text()}).then(function(v){v=(v||'').trim();if(!v)return;if(location.search.indexOf('v=')>=0)return;if(sessionStorage.getItem(K)===v)return;sessionStorage.setItem(K,v);location.replace(location.pathname+'?v='+encodeURIComponent(v));}).catch(function(){});}catch(e){}})();</script>"

ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import bank_writing as bw  # noqa: E402

# 每個 Part 1 任務的「筆記檢查」：每條筆記要出現哪類字眼才算回應到
CHECKS = {
    "w1e1": [
        ["too", "also", "looking forward", "can't wait", "cant wait", "excited"],
        ["5 km", "five km", "five kilomet", "yes", "fine", "no problem", "ok", "good distance"],
        ["don't worry", "dont worry", "no problem", "bus", "train", "walk", "cycle", "dad", "mum", "can get"],
        ["sandwich", "fruit", "cake", "pizza", "snack", "water", "juice", "food", "cook", "bring"],
    ],
    "w1e2": [
        ["thanks", "thank you", "helpful", "great"],
        ["agree", "think", "good idea", "classical", "i like", "sounds"],
        ["sorry", "but", "can't", "cant", "broken", "instead", "computer", "tablet"],
        ["ask", "mr", "mrs", "ms", "teacher", "suggest", "why don't we", "what about"],
    ],
    "w1e3": [
        ["yes", "love to", "would love", "count me in", "sure"],
        ["nine", "9", "fine", "ok", "early", "ready", "on time"],
        ["thanks", "thank you", "but", "own bike", "repaired", "mine", "no need"],
        ["sandwich", "fruit", "water", "snack", "ice cream", "bring", "buy", "lunch"],
    ],
    "w1e4": [
        ["welcome", "glad", "thank", "no problem"],
        ["why don't", "let's", "lets", "could", "suggest", "library", "lunchtime", "meet"],
        ["sorry", "can't", "cant", "football", "practice", "instead", "thursday", "another day"],
        ["yes", "ok", "perfect", "fine", "sure", "thank your mum", "great"],
    ],
}


def main():
    data = json.dumps({"email": bw.EMAIL_TASKS, "p2": bw.PART2_SETS,
                       "checks": CHECKS}, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.replace("/*__BANK__*/", "var BANKW=" + data + ";")
    out = os.path.join(ROOT, "writing.html")
    if "</body>" in html:
        _i = html.rfind("</body>")
        html = html[:_i] + VER_SNIPPET + html[_i:]

    with io.open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out, len(html), "chars")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>PET Writing 練習 · B1 Preliminary</title>
<style>
:root{--paper:#f5f2ea;--card:#fff;--ink:#1f2430;--dim:#6b7280;--line:#ded7c6;--acc:#2563eb;--ok:#0f766e;--bad:#b91c1c;--warn:#b45309}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans TC",serif;-webkit-text-size-adjust:100%}
header{position:sticky;top:0;z-index:9;background:rgba(245,242,234,.97);border-bottom:1px solid var(--line);padding:8px 12px;backdrop-filter:blur(6px)}
nav{display:flex;gap:6px;overflow-x:auto;max-width:760px;margin:0 auto}
nav button,nav a{flex:0 0 auto;background:#fff;border:1px solid var(--line);color:var(--dim);border-radius:999px;padding:6px 13px;font-size:14px;cursor:pointer;text-decoration:none;font-family:inherit}
nav button.on{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px 12px 70px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:14px;box-shadow:0 1px 2px rgba(0,0,0,.04)}
h1{font-size:19px;margin:0 0 6px;letter-spacing:.01em}
h2{font-size:16.5px;margin:0 0 8px}
h3{font-size:15px;margin:14px 0 6px}
p{margin:0 0 9px}
.muted{color:var(--dim);font-size:13.5px;line-height:1.55}
.big-rule{border:0;border-top:2px solid #333;margin:10px 0 12px}
.partline{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin:0 0 4px}
.partline b{font-size:17px}
.inst{font-size:14.5px;margin:0 0 3px}
.inst b{font-weight:700}
.qhead{font-size:15px;font-weight:700;margin:14px 0 4px}
/* ---- email 框 ---- */
.mail{border:2px solid #3a3a3a;border-radius:6px;overflow:hidden;margin:10px 0 12px;background:#fff}
.mailhead{background:#4a4a4a;color:#fff;font-size:13px;letter-spacing:.14em;padding:7px 12px;display:flex;align-items:center;gap:8px;font-weight:700}
.mfield{display:grid;grid-template-columns:104px 1fr;border-bottom:1px solid #cfcfcf}
.mlabel{background:#e2e2e2;color:#333;font-size:12.5px;font-weight:700;padding:5px 10px;border-right:1px solid #cfcfcf}
.mval{padding:5px 10px;font-size:14.5px;border:1px solid #e6e6e6;margin:4px 8px;border-radius:2px}
.mbody{padding:12px 12px 14px}
.prow{display:grid;grid-template-columns:118px 1fr;gap:10px;align-items:center;margin:0 0 10px}
.prow:last-child{margin-bottom:0}
.ptext{border-left:1px dashed #bbb;padding-left:10px;font-size:15px}
.note{font-style:italic;font-size:12.5px;color:#4b5563;line-height:1.35;text-align:right}
.note.plain{text-align:left;border:0}
/* ---- Part 2 公告 ---- */
.ann{border:2px solid #3a3a3a;border-radius:6px;overflow:hidden;margin:10px 0 8px}
.annhead{background:#4a4a4a;color:#fff;font-size:12.5px;letter-spacing:.1em;padding:6px 12px;font-weight:700}
.annbody{padding:14px 14px 16px;text-align:center}
.annbody .t{font-size:23px;font-weight:800;margin:6px 0 10px;letter-spacing:.01em}
.annbody .l{font-size:14.5px;margin:0 0 6px;line-height:1.5}
.firstline{font-style:italic;font-size:16.5px;background:#fbf8f0;border-left:3px solid #c9bfa4;padding:10px 12px;margin:8px 0 4px;border-radius:0 6px 6px 0}
/* ---- 稿紙 ---- */
textarea{width:100%;min-height:230px;background:#fff;color:var(--ink);border:1px solid #cfc7b2;border-radius:8px;padding:12px 14px;font-size:15.5px;line-height:26px;
  background-image:repeating-linear-gradient(#fff 0 25px,#e8e1cd 25px 26px);background-position:0 12px;font-family:inherit;resize:vertical}
textarea:focus{outline:2px solid #c7d7fb}
.wc{color:var(--dim);font-size:13px;margin:6px 0 0;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.btn{display:inline-block;background:var(--acc);color:#fff;border:0;border-radius:10px;padding:11px 16px;font-size:15px;font-weight:700;cursor:pointer;font-family:inherit}
.btn.ghost{background:#fff;border:1px solid var(--acc);color:var(--acc)}
.btn.grey{background:#ece7da;color:#4b5563}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
details{margin-top:10px}
summary{cursor:pointer;color:var(--dim);font-size:13.5px}
.transcript{background:#fbf8f0;border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:14px;white-space:pre-wrap;margin-top:8px}
.chk{font-size:14px;color:#3f4657;padding:3px 0}
/* ---- 批改 ---- */
.marks{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0}
.mk{background:#fbf8f0;border:1px solid var(--line);border-radius:8px;text-align:center;padding:8px 4px}
.mk .k{font-size:12px;color:var(--dim);font-weight:700}
.mk .v{font-size:22px;font-weight:800}
.total{font-size:15px;font-weight:800;margin:4px 0 10px}
.verdict{border-radius:10px;padding:10px 12px;font-size:14.5px;margin:8px 0}
.verdict.ok{background:#e9f7f3;border:1px solid #9fd8c8;color:#0b5c4f}
.verdict.mid{background:#fdf6e3;border:1px solid #e6cf9b;color:#7c4a03}
.verdict.bad{background:#fdeaea;border:1px solid #efb4b4;color:#8c1c1c}
.tips{margin:6px 0 0;padding-left:18px;font-size:13.5px;color:#3f4657}
.tips li{margin:3px 0}
.tick{display:flex;gap:14px;flex-wrap:wrap;margin:8px 0}
.tick label{display:flex;align-items:center;gap:6px;font-size:14px;background:#fbf8f0;border:1px solid var(--line);border-radius:8px;padding:6px 10px;cursor:pointer}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:7px 4px;text-align:left;border-bottom:1px solid var(--line)}
th{color:var(--dim);font-size:12.5px;font-weight:700}
td a{color:var(--acc);font-weight:700;text-decoration:none}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);background:#1f2937;color:#fff;border-radius:10px;padding:10px 16px;font-size:14px;opacity:0;transition:.25s;z-index:99;pointer-events:none;max-width:90vw}
#toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
@media(max-width:600px){
  .prow{grid-template-columns:1fr;gap:2px}
  .note{text-align:left;padding-left:2px}
  .note:before{content:"\270E ";font-style:normal}
  .ptext{border-left:0;padding-left:0}
  .marks{grid-template-columns:repeat(4,1fr)}
}
</style>
</head>
<body>
<header><nav id="tabs"></nav></header>
<main id="app"></main>
<script>
/*__BANK__*/
var E=BANKW.email, P=BANKW.p2, CHK=BANKW.checks;
var LOGKEY='pet_exam_log_v2', STORE='pet_writing_v1', SEEDK='pet_writing_seed_v1';
var PING_TOPIC='pet-serina-7h3k9x';

/* ---------- 小工具 ---------- */
function esc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function paras(s){ return esc(s||'').split(/\n\s*\n/).map(function(p){ return '<p>'+p.replace(/\n/g,'<br>')+'</p>'; }).join(''); }
function words(t){ return (String(t||'').trim().match(/[A-Za-z0-9'\u2019-]+/g)||[]).length; }
function sents(t){ return String(t||'').split(/[.!?]+/).filter(function(x){ return x.trim().length>1; }); }
function lc(t){ return String(t||'').toLowerCase(); }
function countAny(t,arr){ var s=lc(t),n=0; arr.forEach(function(k){ if(s.indexOf(k)>=0) n++; }); return n; }
function hits(t,arr){ var s=lc(t); return arr.filter(function(k){ return s.indexOf(k)>=0; }); }
function toast(m){ var t=document.getElementById('toast');
  if(!t){ t=document.createElement('div'); t.id='toast'; document.body.appendChild(t); }
  t.textContent=m; t.classList.add('on'); setTimeout(function(){ t.classList.remove('on'); },2800); }

/* ---------- 紀錄 ---------- */
function loadLog(){ try{ var a=JSON.parse(localStorage.getItem(LOGKEY)||'[]'); return Array.isArray(a)?a:[]; }catch(e){ return []; } }
function saveLog(a){ try{ localStorage.setItem(LOGKEY,JSON.stringify(a.slice(0,300))); }catch(e){} }
function fmtDate(iso){ var d=new Date(iso);
  return (d.getMonth()+1)+'/'+d.getDate()+' '+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2); }

/* ---------- 抽題（每次換一份） ---------- */
function mulberry32(a){ return function(){ a|=0; a=a+0x6D2B79F5|0; var t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; }
function drawPaper(seed){
  var rnd=mulberry32(seed);
  return {seed:seed,
    email:E[Math.floor(rnd()*E.length)].id,
    p2:P[Math.floor(rnd()*P.length)].id};
}
function findEmail(id){ for(var i=0;i<E.length;i++) if(E[i].id===id) return E[i]; return E[0]; }
function findP2(id){ for(var i=0;i<P.length;i++) if(P[i].id===id) return P[i]; return P[0]; }

/* ---------- 狀態 ---------- */
var S={paper:null,texts:{p1:'',p2:''},pick:'',marks:{}};
(function(){
  var seed=parseInt(localStorage.getItem(SEEDK)||'1',10)||1, raw=null;
  try{ raw=JSON.parse(localStorage.getItem(STORE)||'null'); }catch(e){}
  if(raw && raw.paper){ S=Object.assign(S,raw); S.paper=drawPaper(raw.paper.seed); }
  else S.paper=drawPaper(seed);
})();
function save(){ try{ localStorage.setItem(STORE,JSON.stringify(S)); localStorage.setItem(SEEDK,String(S.paper.seed)); }catch(e){} }
function newPaper(){
  S.paper=drawPaper(S.paper.seed+1); S.texts={p1:'',p2:''}; S.pick=''; S.marks={}; save();
  view='paper'; render(); window.scrollTo(0,0);
}

/* ---------- 評分（B1 rubric 粗估：Content / Communicative Achievement / Organisation / Language） ---------- */
var CONN=['because','so','but','and','also','however','although','when','if','while','then','after that','finally','for example','in my opinion','first','then','suddenly','instead','too'];
var B1=['because','although','if','when','which','who','that','will','would','have been','has been','going to','didn\'t','was','were','more than','the best','could'];
var ERR=[[' i ',' I '],['am agree','agree'],['peoples','people'],['informations','information'],['he don\'t','he doesn\'t'],['she don\'t','she doesn\'t'],['did went','went'],['more better','better'],['advices','advice']];

function markEmail(t, task){
  var w=words(t), ss=sents(t), chk=CHK[task.id]||[];
  var matched=[], missed=[];
  chk.forEach(function(kw,i){ (hits(t,kw).length? matched:missed).push(i+1); });
  /* C: 四個筆記 */
  var c = matched.length/4*5; if(w<80) c-=1; if(w<60) c-=1; if(w>135) c-=0.5;
  /* CA: 書信禮儀 */
  var ca = 0;
  if(/^\s*(hi|hello|dear|hey)/i.test(t)) ca+=1.5;
  if(/(see you|best wishes|write back|take care|thanks|bye|regards)/i.test(lc(t))) ca+=1.5;
  if(/\?/.test(t)) ca+=1;
  if(/(could|would|please|thanks|thank you|why don't|shall we)/i.test(lc(t))) ca+=1;
  /* O: 分段＋連接詞 */
  var np=(String(t||'').trim().split(/\n\s*\n/).filter(function(x){return x.trim().length>0;})).length;
  var nc=countAny(t,CONN);
  var o = (np>=3?3:np===2?2:1) + (nc>=5?2:nc>=3?1.5:nc>=1?1:0);
  /* L: 語言 */
  var l=0, avg=w/Math.max(1,ss.length);
  l += (avg>=8&&avg<=20)?1.5:0.5;
  var uniq={}; (lc(t).match(/[a-z']+/g)||[]).forEach(function(x){ uniq[x]=1; });
  var ttr=Object.keys(uniq).length/Math.max(1,(lc(t).match(/[a-z']+/g)||[]).length);
  l += ttr>=0.55?1.5:ttr>=0.42?1:0.5;
  var nb=countAny(t,B1); l += nb>=4?1.5:nb>=2?1:0.5;
  if(w>=85) l+=0.5;
  var errs=[]; if(/(^|[\s(])i([\s.,!?;:)]|$)/.test(String(t||''))) errs.push('i → I'); ERR.forEach(function(p){ var k=p[0].trim(); if(k!=='i' && lc(t).indexOf(p[0])>=0) errs.push(k); });
  l -= Math.min(2, errs.length*0.5);
  if(w<95) c=Math.min(c,4);
  if(!(/^\s*(hi|hello|dear|hey)/i.test(t) && /(see you|best wishes|write back|take care|bye|regards)/i.test(lc(t)))) ca=Math.min(ca,4);
  if(w<100 || errs.length || ttr<0.5) l=Math.min(l,4);
  return finish(t,{c:c,ca:ca,o:o,l:l},errs,matched,missed,w);
}

function markP2(t, task, kind){
  var w=words(t), ss=sents(t), nc=countAny(t,CONN);
  var c=0, ca=0, o=0, l=0, extra=[];
  var firstLine=(String(t||'').trim().split(/\n/)[0]||'').trim();
  if(kind==='story'){
    var want=lc(task.story.first);
    c += lc(t).indexOf(want.slice(0,28))>=0?2:0;
    if(lc(t).indexOf(want.slice(0,28))<0) extra.push('開頭一定要照抄：'+task.story.first);
    c += (/\n\s*\n/.test(t)?1:0) + (w>=85?1.5:0) + (/(then|after that|suddenly|finally|in the end)/i.test(t)?1.5:0);
    ca = (/["\u201c\u201d]/.test(t)?1.5:0.5) + (/(suddenly|then|finally|in the end|after that)/i.test(lc(t))?2:0) + 1.5;
    o = (String(t).trim().split(/\n\s*\n/).filter(function(x){return x.trim();}).length>=3?3:2) + (nc>=5?2:nc>=3?1.5:1);
  } else {
    var title = firstLine.length>0 && firstLine.split(/\s+/).length<=9 && firstLine.indexOf('.')<0;
    c += (title?1.5:0) + (w>=85?2:0.5) + (/(because|so that|for example|such as)/i.test(t)?1.5:0);
    if(!title) extra.push('文章開頭加一個短標題（像公告上的題目）');
    ca = (/(i think|in my opinion|i believe|i prefer|i'd choose|i would choose)/i.test(lc(t))?2:0.5)
       + (/(you|your)/i.test(lc(t))?1.5:0.5) + (title?1.5:0);
    o = (String(t).trim().split(/\n\s*\n/).filter(function(x){return x.trim();}).length>=3?3:2) + (nc>=5?2:nc>=3?1.5:1);
  }
  var avg=w/Math.max(1,ss.length);
  l = ((avg>=8&&avg<=20)?1.5:0.5) + (w>=85?0.5:0);
  var nb=countAny(t,B1); l += nb>=4?1.5:nb>=2?1:0.5;
  var uniq={}; (lc(t).match(/[a-z']+/g)||[]).forEach(function(x){ uniq[x]=1; });
  var ttr=Object.keys(uniq).length/Math.max(1,(lc(t).match(/[a-z']+/g)||[]).length);
  l += ttr>=0.55?1.5:ttr>=0.42?1:0.5;
  var errs=[]; if(/(^|[\s(])i([\s.,!?;:)]|$)/.test(String(t||''))) errs.push('i → I'); ERR.forEach(function(p){ var k=p[0].trim(); if(k!=='i' && lc(t).indexOf(p[0])>=0) errs.push(k); });
  l -= Math.min(2, errs.length*0.5);
  if(w<90) c=Math.min(c,4);
  if(w<100 || errs.length || ttr<0.5) l=Math.min(l,4);
  var r=finish(t,{c:c,ca:ca,o:o,l:l},errs,[],[],w);
  r.extra=extra;
  return r;
}

function finish(t,m,errs,matched,missed,w){
  var out={c:clamp(m.c),ca:clamp(m.ca),o:clamp(m.o),l:clamp(m.l)};
  out.total=out.c+out.ca+out.o+out.l;
  out.words=w; out.errs=errs||[]; out.matched=matched||[]; out.missed=missed||[];
  out.tips=[];
  if(w<85) out.tips.push('字數 '+w+' 字，官方要求「about 100 words」— 再寫 2\u20133 句就到達。');
  if(w>135) out.tips.push('字數偏多（'+w+'），考試時間有限，練習控制在 100\u2013110 字。');
  if(out.o<=2) out.tips.push('多分幾段（開頭 1 句、中間 2\u20133 句、結尾 1 句），再用 because / so / but / also 連接。');
  if(out.l<=2) out.tips.push('句子太短或太像：試著用 when / if / because / which 串成一個長句。');
  if((errs||[]).length) out.tips.push('看到常見錯誤：'+errs.join('、')+'。');
  return out;
}
function clamp(v){ v=Math.round(v); if(v<0) v=0; if(v>5) v=5; return v; }
function verdict(total){
  if(total>=15) return ['ok','達到 B1（PET）水準 — 這個程度在真考大約是 Pass 以上。'];
  if(total>=12) return ['ok','達到 B1 邊緣 — 內容夠，但語言還要更穩（多檢查時態與連接詞）。'];
  if(total>=9)  return ['mid','接近 B1 — 意思看得懂，但句型與段落還不到 PET 的穩定度。'];
  return ['bad','還沒達到 PET 標準 — 先把「每個提示都回應」＋「每段至少 2 句」做到。'];
}

/* ---------- 畫面 ---------- */
var view='paper', ATT=null;

function paperView(){
  var em=findEmail(S.paper.email), p2=findP2(S.paper.p2);
  var h='';
  h+='<div class="card"><div class="partline"><h1>WRITING</h1><span class="muted">45 minutes</span></div>'+
     '<p class="muted">B1 Preliminary 格式：Part 1 一定要寫，Part 2 兩題選一題，兩篇各約 100 字。'+
     '這份試卷 #'+S.paper.seed+'（按下面「換一份新題」可重抽）。</p></div>';

  /* ---- Part 1 ---- */
  h+='<div class="card"><div class="partline"><b>Part 1</b><span class="muted">email</span></div><hr class="big-rule">'+
     '<p class="inst"><b>You must answer this question.</b></p>'+
     '<p class="inst">Write your answer in about <b>100 words</b> on the answer sheet.</p>'+
     '<p class="qhead">Question 1</p>'+
     '<p class="inst">Read this email from your English-speaking friend '+esc(em.friend)+' and the notes you have made.</p>';
  h+='<div class="mail"><div class="mailhead">\u2709 EMAIL</div>'+
     '<div class="mfield"><span class="mlabel">From:</span><span class="mval">'+esc(em.friend)+'</span></div>'+
     '<div class="mfield"><span class="mlabel">Subject:</span><span class="mval">'+esc(em.subject)+'</span></div>'+
     '<div class="mbody">';
  em.body.forEach(function(txt,i){
    var nt=null; (em.notes||[]).forEach(function(n){ if(n.p===i) nt=n.text; });
    h+='<div class="prow"><div class="note">'+(nt?esc(nt):'')+'</div><div class="ptext">'+esc(txt)+'</div></div>';
  });
  h+='</div></div>';
  h+='<p class="inst" style="margin-top:10px"><b>Write your email to '+esc(em.friend)+' using all the notes.</b></p>';
  h+='<textarea id="ta1" placeholder="Hi '+esc(em.friend)+',\n\n...">'+esc(S.texts.p1||'')+'</textarea>'+
     '<div class="wc"><span id="wc1">0 words</span><span class="muted">建議 90\u2013110 字</span></div>'+
     '<div class="row"><button class="btn" id="rec1">批改並記錄這篇</button>'+
     '<button class="btn grey" id="newP1">換一份新題</button></div>'+
     '<div id="mk1"></div>'+
     '<details><summary>\u770b範文（先自己寫完再看）</summary><div class="transcript">'+paras(em.sample)+'</div>'+
     '<h3>自我檢查</h3>'+em.checklist.map(function(c){ return '<div class="chk">\u2610 '+esc(c)+'</div>'; }).join('')+
     '</details></div>';

  /* ---- Part 2 ---- */
  h+='<div class="card"><div class="partline"><b>Part 2</b><span class="muted">article or story</span></div><hr class="big-rule">'+
     '<p class="inst"><b>Choose one of these questions.</b></p>'+
     '<p class="inst">Write your answer in about <b>100 words</b> on the answer sheet.</p>';

  /* Q2 文章 */
  var a=p2.article;
  h+='<p class="qhead">'+esc(a.q)+'</p><p class="inst">'+esc(a.where)+'</p>'+
     '<div class="ann"><div class="annhead">'+esc(a.head)+'</div><div class="annbody">'+
     '<div class="t">'+esc(a.title)+'</div>'+
     a.lines.map(function(l,i){ return '<p class="l"'+(i===a.lines.length-1?' style="margin-top:8px"':'')+'>'+esc(l)+'</p>'; }).join('')+
     '</div></div><p class="inst"><b>'+esc(a.prompt)+'</b></p>'+
     '<textarea id="ta2a" placeholder="Write your article here…">'+esc(S.pick==='article'?S.texts.p2:'')+'</textarea>'+
     '<div class="wc"><span id="wc2a">0 words</span></div>'+
     '<div class="row"><button class="btn ghost" id="rec2a">批改並記錄這一篇（文章）</button></div>'+
     '<div id="mk2a"></div>';

  h+='<p class="muted" style="text-align:center;margin:16px 0 4px">~ OR ~</p>';

  /* Q3 故事 */
  var st=p2.story;
  h+='<p class="qhead">'+esc(st.q)+'</p><p class="inst">'+esc(st.where)+'</p>'+
     '<p class="inst"><b>Your story must begin with this sentence.</b></p>'+
     '<div class="firstline">'+esc(st.first)+'</div><p class="inst"><b>'+esc(st.prompt)+'</b></p>'+
     '<textarea id="ta2b" placeholder="'+esc(st.first)+' …">'+esc(S.pick==='story'?S.texts.p2:'')+'</textarea>'+
     '<div class="wc"><span id="wc2b">0 words</span></div>'+
     '<div class="row"><button class="btn ghost" id="rec2b">批改並記錄這一篇（故事）</button></div>'+
     '<div id="mk2b"></div>'+
     '<details><summary>看範文（先自己寫完再看）</summary>'+
     '<h3>Part 2 文章範文</h3><div class="transcript">'+paras(a.sample)+'</div>'+
     '<h3>Part 2 故事範文</h3><div class="transcript">'+paras(st.sample)+'</div>'+
     '<h3>自我檢查</h3>'+p2.checklist.map(function(c){ return '<div class="chk">\u2610 '+esc(c)+'</div>'; }).join('')+
     '</details></div>';

  h+='<div class="card"><p class="muted">批改是「規則式粗估」（內容有沒有回應提示、段落、連接詞、句型豐富度、常見錯誤），'+
     '不是劍橋考官評分；發音與真正文法正確性仍要靠老師或口說練習。想看更細的批改，把作文貼到 Discord 給我。</p></div>';
  return h;
}

function marksHtml(m){
  var v=verdict(m.total);
  var h='<div class="marks">'+
    '<div class="mk"><div class="k">Content</div><div class="v">'+m.c+'</div></div>'+
    '<div class="mk"><div class="k">Comm. Ach.</div><div class="v">'+m.ca+'</div></div>'+
    '<div class="mk"><div class="k">Organisation</div><div class="v">'+m.o+'</div></div>'+
    '<div class="mk"><div class="k">Language</div><div class="v">'+m.l+'</div></div></div>'+
    '<div class="total">合計 '+m.total+' / 20 \u00b7 '+m.words+' words</div>'+
    '<div class="verdict '+v[0]+'">'+esc(v[1])+'</div>';
  if(m.matched&&m.matched.length) h+='<p class="muted">\u2714 有回應到的筆記：第 '+m.matched.join('、')+' 條</p>';
  if(m.missed&&m.missed.length) h+='<p class="muted" style="color:#b91c1c">\u2718 沒回應到：第 '+m.missed.join('、')+' 條（每個筆記都要寫到）</p>';
  if(m.tips&&m.tips.length) h+='<ul class="tips">'+m.tips.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
  if(m.extra&&m.extra.length) h+='<ul class="tips">'+m.extra.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
  return h;
}

function historyView(){
  var log=loadLog().filter(function(a){ return a.sec==='writing'; });
  var h='<div class="card"><h1>寫作紀錄</h1><p class="muted">每次按「批改並記錄」就存一筆（與模擬考頁共用同一本紀錄，上限 300 筆）。</p>';
  if(!log.length) h+='<p class="muted">還沒有紀錄。去上面寫一篇就會出現。</p>';
  else{
    var avg=0,n=0; log.forEach(function(a){ if(a.marks){ avg+=a.marks.total; n++; } });
    if(n) h+='<p class="muted">平均 '+(avg/n).toFixed(1)+' / 20（'+n+' 篇有評分）</p>';
    h+='<table><tr><th>時間</th><th>題目</th><th>字數</th><th>分數</th></tr>';
    log.forEach(function(a){
      h+='<tr><td><a href="javascript:void 0" data-att="'+a.id+'">'+fmtDate(a.ts)+'</a></td>'+
         '<td>'+esc(a.part||'')+'</td><td>'+a.words+'</td>'+
         '<td><b>'+(a.marks? a.marks.total+'/20':'—')+'</b></td></tr>';
    });
    h+='</table>';
  }
  h+='<div class="row"><button class="btn ghost" id="expLog">匯出 JSON</button></div></div>';
  return h;
}

function reviewFileName(a){
  var d=new Date(a.ts), z=function(n){return (n<10?'0':'')+n;};
  return 'PET寫作檢討_'+d.getFullYear()+z(d.getMonth()+1)+z(d.getDate())+'.html';
}
function downloadReview(){
  var a=ATT; if(!a){ toast('沒有可匯出的紀錄'); return; }
  var app=document.getElementById('app'), box=app?app.cloneNode(true):null;
  if(box){
    box.querySelectorAll('.row').forEach(function(r){ r.remove(); });
    box.querySelectorAll('button,a.btn').forEach(function(b){ b.remove(); });
  }
  var css='';
  document.querySelectorAll('style').forEach(function(s){ css+=s.textContent+'\\n'; });
  var extra='body{background:#fff!important;color:#111!important;margin:0;padding:18px}'+
    '.wrap{max-width:840px;margin:0 auto}'+
    '.card{background:#fff!important;border:1px solid #d9d9d9!important;color:#111!important}'+
    '.muted{color:#555!important}.transcript{background:#f7f7f7!important;color:#111!important}'+
    '.mk{background:#fff!important;color:#111!important;border-color:#ddd!important}'+
    '@media print{body{padding:0}.card{break-inside:avoid}}';
  var title='PET 寫作檢討 · '+(a.part||'Writing');
  var html='<!doctype html><html lang="zh-TW"><head><meta charset="utf-8">'+
    '<meta name="viewport" content="width=device-width,initial-scale=1">'+
    '<title>'+title+'</title><style>'+css+extra+'</style></head><body><div class="wrap">'+
    (box?box.innerHTML:'')+'</div></body></html>';
  var blob=new Blob([html],{type:'text/html;charset=utf-8'});
  var url=URL.createObjectURL(blob), el=document.createElement('a');
  el.href=url; el.download=reviewFileName(a);
  document.body.appendChild(el); el.click(); el.remove();
  setTimeout(function(){ URL.revokeObjectURL(url); },5000);
  toast('檢討檔案已下載，可用瀏覽器開啟或列印');
}

function attemptView(){
  var a=ATT;
  if(!a) return '<div class="card"><p>找不到紀錄。</p></div>';
  var h='<div class="card"><h1>'+esc(a.part||'Writing')+'</h1>'+
        '<p class="muted">'+new Date(a.ts).toLocaleString('zh-TW')+' \u00b7 '+a.words+' words</p>';
  if(a.marks) h+=marksHtml(a.marks);
  h+='<div class="row"><button class="btn grey" data-go="history">回列表</button>'+
     '<button class="btn" id="dlrev">下載檢討檔案</button><button class="btn grey" data-del="'+a.id+'">刪除這筆</button></div></div>';
  h+='<div class="card"><h2>你寫的</h2><div class="transcript">'+paras(a.text||'（空白）')+'</div>';
  h+='<h3>範文</h3><div class="transcript">'+paras(a.sample||'')+'</div></div>';
  return h;
}

function render(){
  var app=document.getElementById('app');
  if(view==='paper') app.innerHTML=paperView();
  else if(view==='history') app.innerHTML=historyView();
  else app.innerHTML=attemptView();
  var dr=document.getElementById('dlrev'); if(dr) dr.onclick=downloadReview;

  document.getElementById('tabs').innerHTML=
    '<a href="exam.html">模擬考</a>'+
    '<a href="index.html">單字</a>'+
    ['paper','history'].map(function(v){
      var label={paper:'寫作題',history:'紀錄'}[v];
      return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
    }).join('');

  if(view==='paper'){
    var ta1=document.getElementById('ta1'), wc1=document.getElementById('wc1');
    function upd1(){ var n=words(ta1.value); wc1.textContent=n+' words'+(n<85?' · 太少':(n>135?' · 太多':'')); }
    ta1.addEventListener('input',function(){ S.texts.p1=ta1.value; save(); upd1(); }); upd1();
    document.getElementById('rec1').onclick=function(){ doRecord('Part 1 email', ta1.value, 'mk1'); };
    document.getElementById('newP1').onclick=newPaper;

    var ta2a=document.getElementById('ta2a'), wc2a=document.getElementById('wc2a');
    function upd2a(){ wc2a.textContent=words(ta2a.value)+' words'; }
    ta2a.addEventListener('input',function(){ if(S.pick==='article'||!S.pick){ S.pick='article'; S.texts.p2=ta2a.value; save(); } upd2a(); }); upd2a();
    document.getElementById('rec2a').onclick=function(){ doRecord('Part 2 article', ta2a.value, 'mk2a', 'article'); };

    var ta2b=document.getElementById('ta2b'), wc2b=document.getElementById('wc2b');
    function upd2b(){ wc2b.textContent=words(ta2b.value)+' words'; }
    ta2b.addEventListener('input',function(){ S.pick='story'; S.texts.p2=ta2b.value; save(); upd2b(); }); upd2b();
    document.getElementById('rec2b').onclick=function(){ doRecord('Part 2 story', ta2b.value, 'mk2b', 'story'); };
  }
  if(view==='history'){
    var ex=document.getElementById('expLog');
    if(ex) ex.onclick=function(){
      var blob=new Blob([JSON.stringify(loadLog().filter(function(a){return a.sec==='writing';}),null,2)],{type:'application/json'});
      var a2=document.createElement('a'); a2.href=URL.createObjectURL(blob);
      a2.download='pet-writing-'+new Date().toISOString().slice(0,10)+'.json';
      document.body.appendChild(a2); a2.click(); a2.remove();
    };
  }
}

/* ---------- 記錄 ---------- */
function doRecord(part,text,targetId,kind){
  text=String(text||'').trim();
  if(!text){ toast('還沒寫東西'); return; }
  var em=findEmail(S.paper.email), p2=findP2(S.paper.p2);
  var m = kind? markP2(text,p2,kind) : markEmail(text,em);
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:'writing',part:part,
    words:words(text),text:text,marks:m,score:null,total:null,seed:S.paper.seed,
    qid: kind? (p2.id+'_'+kind) : em.id,
    sample: kind? (kind==='story'?p2.story.sample:p2.article.sample) : em.sample};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  var box=document.getElementById(targetId);
  if(box) box.innerHTML=marksHtml(m);
  toast('已記錄 · '+m.total+'/20');
  pingDone(part, m.total, 20, words(text)+' 字');
  if(box) box.scrollIntoView({behavior:'smooth',block:'center'});
}

function pingDone(part,total,max,extra){
  try{
    var payload={topic:PING_TOPIC,title:'\u2705 PET Writing \u5b8c\u6210',
      message:part+' \u00b7 '+total+'/'+max+' \u00b7 '+extra+' \u00b7 \u8a66\u5377 #'+S.paper.seed,
      tags:['memo']};
    fetch('https://ntfy.sh/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)}).catch(function(){});
  }catch(e){}
}

document.addEventListener('click',function(e){
  var go=e.target.closest('[data-go]');
  if(go){ view=go.getAttribute('data-go'); if(view!=='attempt') ATT=null; render(); window.scrollTo(0,0); return; }
  var at=e.target.closest('[data-att]');
  if(at){ var id=Number(at.getAttribute('data-att'));
    var f=loadLog().filter(function(x){ return x.id===id; })[0];
    if(f){ ATT=f; view='attempt'; render(); window.scrollTo(0,0); } return; }
  var dl=e.target.closest('[data-del]');
  if(dl){ if(confirm('刪除這筆紀錄？')){ var did=Number(dl.getAttribute('data-del'));
      saveLog(loadLog().filter(function(x){ return x.id!==did; })); ATT=null; view='history'; render(); } return; }
});

render();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
