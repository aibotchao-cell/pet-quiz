# -*- coding: utf-8 -*-
"""組裝 PET 全真模擬考網站：把題庫（可抽題）打包進 exam.html。

  python tools/build_v2.py            # 只輸出 exam.html
  ~/.venvs/tts/Scripts/python.exe tools/build_v2.py --audio   # 同時補齊缺少的音檔
"""
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import exam_content as legacy          # noqa: E402
import bank_reading as br              # noqa: E402
import bank_reading_b as brb           # noqa: E402
import bank_listening as bl            # noqa: E402

FORCE_AUDIO = "--audio" in sys.argv


# --------------------------------------------------------------------------
# 舊題庫 → 題庫格式（保留原題目，補上固定 id）
# --------------------------------------------------------------------------
def legacy_sets():
    R = legacy.READING
    out = {"r1": [], "r2": [], "r3": [], "r4": [], "r5": [], "r6": []}
    for p in R:
        t = p.get("type")
        if t == "mc":
            for i, it in enumerate(p["items"], 1):
                out["r1"].append({"id": "r1a%02d" % i, "notice": it.get("text", ""),
                                  "q": it["q"], "o": it["o"], "a": it["a"], "why": it["why"]})
        elif t == "match":
            out["r2"].append({"id": "r2x01", "people": p["people"], "options": p["options"],
                              "answer": p["answer"], "why": p["why"]})
        elif t == "mc_passage":
            out["r3"].append({"id": "r3x01", "title": p.get("title", ""), "passage": p["passage"],
                              "items": p["items"]})
        elif t == "gapped":
            out["r4"].append({"id": "r4x01", "title": p.get("title", ""), "passage": p["passage"],
                              "sentences": p["sentences"], "answer": p["answer"], "why": p["why"]})
        elif t == "mccloze":
            out["r5"].append({"id": "r5x01", "title": p.get("title", ""), "passage": p["passage"],
                              "items": p["items"]})
        elif t == "opencloze":
            out["r6"].append({"id": "r6x01", "title": p.get("title", ""), "passage": p["passage"],
                              "items": p["items"]})

    L = legacy.LISTENING
    out.update({"l1": [], "l2": [], "l3": [], "l4": []})
    for p in L:
        if p.get("groups"):
            key = "l1" if p["part"] == "Part 1" else "l2"
            for i, g in enumerate(p["groups"], 1):
                it = g["items"][0]
                out[key].append({"id": ("l1a%02d" if key == "l1" else "l2a%02d") % i,
                                 "audio": g["audio"], "script": g["script"],
                                 "q": it["q"], "o": it["o"], "a": it["a"], "why": it["why"]})
        elif p.get("type") == "gapfill":
            out["l3"].append({"id": "l3x01", "audio": p["audio"], "script": p["script"],
                              "passage": p["passage"], "items": p["items"]})
        else:
            out["l4"].append({"id": "l4x01", "audio": p["audio"], "script": p["script"],
                              "items": p["items"]})
    return out


def build_bank():
    b = legacy_sets()
    b["r1"] += br.R1_ITEMS
    b["r2"] += br.R2_SETS
    b["r3"] += br.R3_SETS
    b["r4"] += br.R4_SETS
    b["r5"] += brb.R5_SETS
    b["r6"] += brb.R6_SETS
    b["l1"] += bl.L1_GROUPS
    b["l2"] += bl.L2_GROUPS
    b["l3"] += bl.L3_SETS
    b["l4"] += bl.L4_SETS
    b["writing"] = legacy.WRITING
    return b


# --------------------------------------------------------------------------
# 音檔
# --------------------------------------------------------------------------
def audio_jobs(bank):
    jobs = []
    for key in ("l1", "l2", "l3", "l4"):
        for item in bank[key]:
            jobs.append((item["audio"], item["script"]))
    return jobs


def ff(args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def make_audio(path, script, tmpdir):
    from gtts import gTTS
    parts = []
    for i, (who, line) in enumerate(script):
        raw = os.path.join(tmpdir, "r%02d.mp3" % i)
        gTTS(line, lang="en", tld="co.uk").save(raw)
        if who == "M":
            out = os.path.join(tmpdir, "m%02d.mp3" % i)
            ff(["ffmpeg", "-y", "-i", raw, "-filter:a", "asetrate=24000*0.90,aresample=24000,atempo=1.1111",
                "-ar", "24000", "-ac", "1", "-b:a", "48k", out])
            parts.append(out)
        else:
            parts.append(raw)
    sil = os.path.join(tmpdir, "sil.mp3")
    ff(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.45",
        "-c:a", "libmp3lame", "-ar", "24000", "-ac", "1", "-b:a", "48k", sil])
    lines = []
    for i, p in enumerate(parts):
        lines.append("file '%s'" % p.replace("\\", "/"))
        if i != len(parts) - 1:
            lines.append("file '%s'" % sil.replace("\\", "/"))
    lst = os.path.join(tmpdir, "list.txt")
    with open(lst, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    ff(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
        "-c:a", "libmp3lame", "-ar", "24000", "-ac", "1", "-b:a", "48k", path])


def ensure_audio(bank):
    import shutil
    import tempfile
    for rel, script in audio_jobs(bank):
        path = os.path.join(ROOT, rel)
        if os.path.exists(path) and not FORCE_AUDIO:
            print("skip", rel)
            continue
        tmp = tempfile.mkdtemp(prefix="pettts_")
        try:
            make_audio(path, script, tmp)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        print("tts", rel)


# --------------------------------------------------------------------------
# HTML
# --------------------------------------------------------------------------
def main():
    bank = build_bank()
    if FORCE_AUDIO or any(not os.path.exists(os.path.join(ROOT, j[0])) for j in audio_jobs(bank)):
        ensure_audio(bank)

    data = json.dumps(bank, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.replace("/*__BANK__*/", "var BANK=" + data + ";")
    out = os.path.join(ROOT, "exam.html")
    with io.open(out, "w", encoding="utf-8") as f:
        f.write(html)
    n = {k: len(v) for k, v in bank.items() if isinstance(v, list)}
    print("wrote", out, len(html), "chars")
    print("bank sizes:", n)


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>PET 全真模擬考 · B1 Preliminary</title>
<style>
:root{--bg:#0f1117;--card:#171a23;--line:#242938;--txt:#e8eaf0;--dim:#8a92a6;--acc:#4d8cff;--ok:#34d399;--bad:#f87171;--warn:#fbbf24}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans TC",sans-serif;-webkit-text-size-adjust:100%}
header{position:sticky;top:0;z-index:9;background:rgba(15,17,23,.96);border-bottom:1px solid var(--line);padding:8px 12px}
nav{display:flex;gap:6px;overflow-x:auto;max-width:760px;margin:0 auto}
nav button{flex:0 0 auto;background:transparent;border:1px solid var(--line);color:var(--dim);border-radius:999px;padding:6px 13px;font-size:14px;cursor:pointer}
nav button.on{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:700}
main{max-width:760px;margin:0 auto;padding:14px 12px 60px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;margin-bottom:14px}
h1{font-size:20px;margin:0 0 8px}
h2{font-size:17px;margin:0 0 10px}
h3{font-size:15px;margin:14px 0 6px}
p{margin:0 0 10px}
.muted{color:var(--dim);font-size:13.5px;line-height:1.55}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:7px 4px;text-align:left}
th{color:var(--dim);font-weight:600;font-size:13px}
tr+tr th,tr+tr td{border-top:1px solid var(--line)}
.part{display:flex;align-items:baseline;gap:8px;margin:0 0 6px}
.part b{font-size:15px;color:#c7d2fe}
.tag{font-size:12px;color:var(--dim);border:1px solid var(--line);border-radius:999px;padding:1px 8px}
.intro{color:var(--dim);font-size:13.5px;margin:0 0 12px}
.q{border-top:1px solid var(--line);padding:12px 0 4px}
.q:first-of-type{border-top:0}
.qt{font-weight:600;display:flex;gap:8px;margin:0 0 8px}
.qn{flex:0 0 22px;height:22px;line-height:22px;text-align:center;background:#232838;border-radius:6px;font-size:12.5px;color:#9fb0d0}
.notice{white-space:pre-wrap;background:#11141c;border:1px dashed #2f3648;border-radius:10px;padding:10px 12px;font-size:14px;margin:0 0 10px;line-height:1.5}
.passage{background:#11141c;border-radius:12px;padding:12px;margin:0 0 10px;font-size:15px;line-height:1.65}
.passage p+p{margin-top:10px}
label.opt{display:block;border:1px solid var(--line);border-radius:10px;padding:9px 12px;margin:0 0 7px;cursor:pointer;font-size:15px}
label.opt.sel{border-color:var(--acc);background:#1b2437}
label.opt input{display:none}
select{background:#11141c;color:var(--txt);border:1px solid #2f3648;border-radius:8px;padding:5px 8px;font-size:14.5px;max-width:100%}
select.inl{margin:0 2px;vertical-align:baseline}
input.gap{background:#11141c;color:var(--txt);border:1px solid #2f3648;border-radius:8px;padding:5px 8px;font-size:14.5px;width:130px}
audio{width:100%;margin:2px 0 10px}
details{margin-top:8px}
summary{cursor:pointer;color:var(--dim);font-size:13.5px}
.transcript{background:#11141c;border-radius:10px;padding:10px 12px;font-size:13.5px;color:#c3cad9;margin-top:8px;white-space:pre-wrap}
.q .opts{margin:4px 0 6px}
.q .opt{font-size:13.5px;padding:3px 9px;border-radius:7px;color:#aab2c4}
.q .opt.ca{background:rgba(52,211,153,.14);color:#6ee7b7;font-weight:700}
.q .opt.wa{background:rgba(248,113,113,.16);color:#fca5a5}
details.src{margin:12px 0}
details.src>summary{cursor:pointer;color:#9fc0ff;font-weight:700;font-size:14px;padding:4px 0}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);background:#1d2a3d;color:#cfe3ff;border:1px solid #33507a;border-radius:12px;padding:10px 16px;font-size:14px;opacity:0;transition:.25s;z-index:99;pointer-events:none}
#toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
.fb{font-size:13.5px;border-radius:10px;padding:9px 11px;margin:6px 0 8px;line-height:1.55}
.fb.ok{background:rgba(52,211,153,.10);border:1px solid rgba(52,211,153,.35)}
.fb.bad{background:rgba(248,113,113,.10);border:1px solid rgba(248,113,113,.35)}
.key{color:#fbbf24;font-weight:700}
.btn{display:inline-block;background:var(--acc);color:#fff;border:0;border-radius:12px;padding:12px 18px;font-size:15px;font-weight:700;cursor:pointer;margin:6px 0 0}
.btn.ghost{background:transparent;border:1px solid var(--acc);color:#9fc0ff}
.btn.grey{background:#232838;color:#c3cad9}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.score{display:flex;gap:18px;align-items:center;justify-content:space-between;margin:6px 0 10px}
.score .big{font-size:44px;font-weight:800;line-height:1}
textarea{width:100%;min-height:190px;background:#11141c;color:var(--txt);border:1px solid #2f3648;border-radius:12px;padding:12px;font-size:15px;line-height:1.6}
.wc{color:var(--dim);font-size:13px;margin:4px 0 0}
.chk{font-size:14px;color:#c3cad9;padding:3px 0}
.timer{position:fixed;right:12px;bottom:12px;background:#232838;border:1px solid var(--line);border-radius:12px;padding:8px 12px;font-variant-numeric:tabular-nums;font-weight:700;font-size:15px}
</style>
</head>
<body>
<header><nav id="tabs"></nav></header>
<main id="app"></main>
<script>
/*__BANK__*/
var RD=BANK.r1,IDX={};
(function(){
  function add(id,sec,part,q,opts,kind,ans,why,notice){
    IDX[id]={id:id,sec:sec,part:part,q:q,opts:opts||null,kind:kind,ans:ans,why:why,notice:notice||null};
  }
  BANK.r1.forEach(function(it){ add(it.id,'reading','Part 1',it.q,it.o,'mc',it.a,it.why,it.notice); });
  BANK.r2.forEach(function(s){ s.people.forEach(function(pe,i){
    add(s.id+'_'+i,'reading','Part 2',pe.name+' \u2014 '+pe.desc,
        s.options.map(function(o){return o.k+'. '+o.txt;}),'letter',s.answer[i],s.why[i]); }); });
  ['r3','r4','r5','r6'].forEach(function(k){
    BANK[k].forEach(function(s){
      if(k==='r4'){ s.answer.forEach(function(a,i){
        add(s.id+'_'+i,'reading','Part 4','Gap ('+(i+1)+')',s.sentences.map(function(o){return o.k+'. '+o.txt;}),
            'letter',a,s.why[i]); }); }
      else if(k==='r6'){ s.items.forEach(function(it,i){
        add(s.id+'_'+i,'reading','Part 6',it.q,null,'word',it.accept,it.why); }); }
      else { s.items.forEach(function(it,i){
        add(s.id+'_'+i,'reading',(k==='r3'?'Part 3':k==='r5'?'Part 5':'Part 3'),it.q,it.o,'mc',it.a,it.why); }); }
    });
  });
  BANK.l1.concat(BANK.l2).forEach(function(g,gi){
    add(g.id,'listening',gi<BANK.l1.length?'Part 1':'Part 2',g.q,g.o,'mc',g.a,g.why); });
  BANK.l3.forEach(function(s){ s.items.forEach(function(it,i){
    add(s.id+'_'+i,'listening','Part 3',it.q,null,'word',it.accept,it.why); }); });
  BANK.l4.forEach(function(s){ s.items.forEach(function(it,i){
    add(s.id+'_'+i,'listening','Part 4',it.q,it.o,'mc',it.a,it.why); }); });
})();

/* ---------- 抽題 ---------- */
var SEEN_KEY='pet_exam_seen_v1', SEED_KEY='pet_exam_seed_v1', STORE='pet_exam_v2';
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function loadSeen(){ try{return JSON.parse(localStorage.getItem(SEEN_KEY)||'{}');}catch(e){return {};} }
function saveSeen(o){ try{localStorage.setItem(SEEN_KEY,JSON.stringify(o));}catch(e){} }
function pickOne(arr,rnd,seen){
  var best=arr.map(function(x){return {x:x,c:seen[x.id]||0};});
  var min=Math.min.apply(null,best.map(function(b){return b.c;}));
  var pool=best.filter(function(b){return b.c===min;}).map(function(b){return b.x;});
  return pool[Math.floor(rnd()*pool.length)];
}
function pickN(arr,n,rnd,seen){
  var copy=arr.slice(), out=[];
  while(out.length<n && copy.length){
    var p=pickOne(copy,rnd,seen);
    out.push(p); copy=copy.filter(function(x){return x.id!==p.id;});
  }
  return out;
}
function drawPaper(seed){
  var rnd=mulberry32(seed), seen=loadSeen();
  var p={seed:seed,
    r1:pickN(BANK.r1,5,rnd,seen).map(function(x){return x.id;}),
    r2:pickOne(BANK.r2,rnd,seen).id,
    r3:pickOne(BANK.r3,rnd,seen).id,
    r4:pickOne(BANK.r4,rnd,seen).id,
    r5:pickOne(BANK.r5,rnd,seen).id,
    r6:pickOne(BANK.r6,rnd,seen).id,
    l1:pickN(BANK.l1,7,rnd,seen).map(function(x){return x.id;}),
    l2:pickN(BANK.l2,6,rnd,seen).map(function(x){return x.id;}),
    l3:pickOne(BANK.l3,rnd,seen).id,
    l4:pickOne(BANK.l4,rnd,seen).id};
  return p;
}
function bumpSeen(p){
  var s=loadSeen();
  p.r1.concat(p.l1,p.l2).forEach(function(id){ s[id]=(s[id]||0)+1; });
  [p.r2,p.r3,p.r4,p.r5,p.r6,p.l3,p.l4].forEach(function(id){ s[id]=(s[id]||0)+1; });
  saveSeen(s);
}
function findSet(k,id){ for(var i=0;i<BANK[k].length;i++){ if(BANK[k][i].id===id) return BANK[k][i]; } return null; }
function findItem(k,id){ for(var i=0;i<BANK[k].length;i++){ if(BANK[k][i].id===id) return BANK[k][i]; } return null; }

/* ---------- 狀態 ---------- */
var S={seed:0,paper:null,answers:{},submitted:{reading:false,listening:false},startedAt:{},writing:{},reveal:{reading:false,listening:false}};
(function(){
  var raw=null; try{raw=JSON.parse(localStorage.getItem(STORE)||'null');}catch(e){}
  var seed=parseInt(localStorage.getItem(SEED_KEY)||'1',10)||1;
  if(raw){ S=Object.assign(S,raw); if(S.paper){ S.paper=drawPaper(S.paper.seed); return; } }
  S.paper=drawPaper(seed);
})();
function save(){ try{localStorage.setItem(STORE,JSON.stringify({seed:S.paper.seed,answers:S.answers,submitted:S.submitted,startedAt:S.startedAt,writing:S.writing})); localStorage.setItem(SEED_KEY,String(S.paper.seed));}catch(e){} }
function newPaper(){
  var seed=parseInt(localStorage.getItem(SEED_KEY)||'1',10)+1;
  localStorage.setItem(SEED_KEY,String(seed));
  bumpSeen(S.paper);
  S.paper=drawPaper(seed); S.answers={}; S.submitted={reading:false,listening:false};
  S.startedAt={}; S.reveal={reading:false,listening:false};
  buildOrder();
  save();
}
var ORDER={reading:[],listening:[]};
function buildOrder(){
  var p=S.paper;
  ORDER.reading=p.r1.slice();
  p.r2_=findSet('r2',p.r2); p.r2_.people.forEach(function(_,i){ ORDER.reading.push(p.r2+'_'+i); });
  ['r3','r4','r5','r6'].forEach(function(k){
    var s=findSet(k,p[k]);
    s.items? s.items.forEach(function(_,i){ ORDER.reading.push(p[k]+'_'+i); })
           : s.answer.forEach(function(_,i){ ORDER.reading.push(p[k]+'_'+i); });
  });
  ORDER.listening=p.l1.concat(p.l2);
  findSet('l3',p.l3).items.forEach(function(_,i){ ORDER.listening.push(p.l3+'_'+i); });
  findSet('l4',p.l4).items.forEach(function(_,i){ ORDER.listening.push(p.l4+'_'+i); });
}
buildOrder();

function norm(s){ return String(s||'').toLowerCase().trim().replace(/[\u2019']/g,"'").replace(/[.,!?;:"\u201c\u201d()]/g,'').replace(/\s+/g,' '); }
function letter(i){ return 'ABCDEFGH'[i]; }
function checkVal(id,v){
  var Q=IDX[id]; if(!Q) return false;
  if(v===undefined||v===null||v==='') return false;
  if(Q.kind==='word') return Q.ans.some(function(a){ return norm(a)===norm(v); });
  return Number(v)===Q.ans;
}
function ansText(id,v){
  var Q=IDX[id];
  if(v===undefined||v===null||v==='') return '\uff08\u672a\u4f5c\u7b54\uff09';
  if(!Q) return String(v);
  if(Q.kind==='mc') return (Q.opts&&Q.opts[v]!==undefined)? letter(Number(v))+'. '+Q.opts[v] : letter(Number(v));
  if(Q.kind==='letter') return (Q.opts&&Q.opts[v]!==undefined)? Q.opts[v] : letter(Number(v));
  return String(v);
}
function keyText(id){
  var Q=IDX[id]; if(!Q) return '';
  if(Q.kind==='word') return Q.ans.join(' / ');
  if(Q.kind==='letter') return (Q.opts&&Q.opts[Q.ans]!==undefined)? Q.opts[Q.ans] : letter(Q.ans);
  return letter(Q.ans)+(Q.opts&&Q.opts[Q.ans]!==undefined? '. '+Q.opts[Q.ans]:'');
}
function esc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function paras(s){ return esc(s).split('\n\n').map(function(p){ return '<p>'+p.replace(/\n/g,'<br>')+'</p>'; }).join(''); }

function setIdOf(id){ var i=id.indexOf('_'); return i>0? id.slice(0,i) : id; }
function scriptHtml(sc){ return '<p>'+sc.map(function(x){ return '<b>'+esc(x[0])+':</b> '+esc(x[1]); }).join('<br>')+'</p>'; }
function findSrc(sid){
  var i,s;
  for(i=0;i<BANK.r1.length;i++){ if(BANK.r1[i].id===sid) return {label:'Part 1 \u00b7 \u77ed\u8a0a\u606f',html:paras(BANK.r1[i].notice||'')}; }
  for(i=0;i<BANK.r2.length;i++){ s=BANK.r2[i]; if(s.id===sid) return {label:'Part 2 \u00b7 \u914d\u5c0d',html:paras(s.title||'')+'<p><b>People</b></p>'+s.people.map(function(x){return '<p>'+esc(x.name)+' \u2014 '+esc(x.desc)+'</p>';}).join('')+'<p><b>Options</b></p>'+s.options.map(function(o){return '<p>'+esc(o.k)+'. '+esc(o.txt)+'</p>';}).join('')}; }
  for(i=0;i<BANK.r3.length;i++){ s=BANK.r3[i]; if(s.id===sid) return {label:'Part 3 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.r4.length;i++){ s=BANK.r4[i]; if(s.id===sid) return {label:'Part 4 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)+'<p><b>Sentences</b></p>'+s.sentences.map(function(o){return '<p>'+esc(o.k)+'. '+esc(o.txt)+'</p>';}).join('')}; }
  for(i=0;i<BANK.r5.length;i++){ s=BANK.r5[i]; if(s.id===sid) return {label:'Part 5 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.r6.length;i++){ s=BANK.r6[i]; if(s.id===sid) return {label:'Part 6 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.l1.length;i++){ s=BANK.l1[i]; if(s.id===sid) return {label:'Part 1 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  for(i=0;i<BANK.l2.length;i++){ s=BANK.l2[i]; if(s.id===sid) return {label:'Part 2 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  for(i=0;i<BANK.l3.length;i++){ s=BANK.l3[i]; if(s.id===sid) return {label:'Part 3 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)+paras(s.passage||'')}; }
  for(i=0;i<BANK.l4.length;i++){ s=BANK.l4[i]; if(s.id===sid) return {label:'Part 4 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  return null;
}
function optsHtml(id,v){
  var Q=IDX[id]; if(!Q||!Q.opts) return '';
  if(Q.kind==='word') return '<div class="opts"><span class="muted">\u63a5\u53d7\u7b54\u6848\uff1a'+esc(Q.ans.join(' / '))+'</span></div>';
  if(Q.kind!=='mc') return '';
  return '<div class="opts">'+Q.opts.map(function(o,i){
    var cls=(i===Q.ans)?' ca':(Number(v)===i?' wa':'');
    return '<div class="opt'+cls+'">'+esc(letter(i))+'. '+esc(o)+'</div>'; }).join('')+'</div>';
}


/* ---------- 作答紀錄 ---------- */
var LOGKEY='pet_exam_log_v2';
function loadLog(){ try{var a=JSON.parse(localStorage.getItem(LOGKEY)||'[]');return Array.isArray(a)?a:[];}catch(e){return [];} }
function saveLog(a){ try{localStorage.setItem(LOGKEY,JSON.stringify(a.slice(0,300)));}catch(e){} }
function recordAttempt(sec){
  var answers={},score=0,ids=ORDER[sec].slice();
  ids.forEach(function(id){ var v=S.answers[id]; if(v!==undefined&&v!==null&&v!==''){ answers[id]=v; } if(checkVal(id,v)) score++; });
  var st=S.startedAt[sec];
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:sec,score:score,total:ids.length,dur:st?Math.round((Date.now()-st)/1000):null,ids:ids,answers:answers,seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  return rec;
}
function recordWriting(part,text){
  var words=(String(text||'').trim().match(/\S+/g)||[]).length;
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:'writing',part:part,words:words,text:text,score:null,total:null,seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  pingDone('writing',null,null,words+' \\u5b57');
  return rec;
}
function band(s,total,sec){
  var r=s/total;
  if(sec==='listening'){
    if(r>=.92) return '160+ (B2 \u7a0b\u5ea6)';
    if(r>=.76) return '150\u2013159 (Pass)';
    if(r>=.64) return '140\u2013149 (Pass \u908a\u7de3)';
    if(r>=.48) return '130\u2013139 (A2)';
    return '130 \u4ee5\u4e0b';
  }
  if(r>=.93) return '160+ (B2 \u7a0b\u5ea6, Grade A/Merit)';
  if(r>=.81) return '153\u2013159 (Pass)';
  if(r>=.70) return '140\u2013152 (Pass \u908a\u7de3)';
  if(r>=.55) return '130\u2013139 (A2)';
  return '130 \u4ee5\u4e0b';
}

/* ---------- 畫面 ---------- */
var view='home', ATT=null, WONLY=false, timerId=null;
var PING_TOPIC='pet-serina-7h3k9x';
function toast(msg){
  var t=document.getElementById('toast');
  if(!t){ t=document.createElement('div'); t.id='toast'; document.body.appendChild(t); }
  t.textContent=msg; t.classList.add('on');
  setTimeout(function(){ t.classList.remove('on'); },2600);
}
function pingDone(sec,score,total,extra){
  try{
    var lab={reading:'Reading',listening:'Listening',writing:'Writing'}[sec]||sec;
    var msg=(score!==null && score!==undefined && total)? (score+'/'+total+' \u00b7 '+extra+' \u5206') : (extra||'');
    var payload={topic:PING_TOPIC,
      title:'\u2705 PET '+lab+' \u5b8c\u6210',
      message:msg+' \u00b7 \u8a66\u5377 #'+S.paper.seed,
      tags:['books'], priority:3};
    fetch('https://ntfy.sh/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(){ toast('\u5df2\u9001\u51fa\u901a\u77e5\uff1aPET '+lab); })
      .catch(function(){});
  }catch(e){}
}
function qBlock(id,q,o){
  var h='<div class="q" data-qb="'+id+'"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(q)+'</p>';
  if(o){ o.forEach(function(t,i){
    h+='<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'">'+
       '<input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }); }
  h+=feedback(id)+'</div>';
  return h;
}
function qnOf(id){
  var i=ORDER.reading.indexOf(id); if(i>=0) return i+1;
  i=ORDER.listening.indexOf(id); if(i>=0) return i+1;
  return '';
}
function feedback(id){
  var Q=IDX[id]; if(!Q) return '';
  var sec=Q.sec;
  if(!S.submitted[sec] || !S.reveal[sec]) return '';
  var ok=checkVal(id,S.answers[id]);
  return '<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'\u2714 \u6b63\u78ba':'\u2718 \u6b63\u89e3\uff1a<span class="key">'+esc(keyText(id))+'</span>')+
         '<br>'+esc(Q.why)+'</div>';
}
function partHead(title,tag,intro){
  return '<div class="part"><b>'+esc(title)+'</b><span class="tag">'+esc(tag)+'</span></div>'+(intro?'<p class="intro">'+esc(intro)+'</p>':'');
}

function readingView(){
  var p=S.paper,h='';
  h+='<div class="card"><h1>Reading <span class="tag" id="rtimer">45:00</span></h1><p class="muted">6 parts \u00b7 32 questions \u00b7 45 minutes</p></div>';
  var ar=document.getElementById('app');

  /* Part 1 */
  h+='<div class="card">'+partHead('Part 1','5 questions','Read the notices and choose the correct answer.')+'';
  p.r1.forEach(function(id){ var it=findItem('r1',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       (it.notice?'<div class="notice">'+esc(it.notice)+'</div>':'')+
       it.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+'</div>'; });
  h+='</div>';

  /* Part 2 */
  var s2=findSet('r2',p.r2);
  h+='<div class="card">'+partHead('Part 2','5 questions','Match each person to the most suitable option. There are three options you will not need.')+
     '<div class="passage">'+s2.options.map(function(o){ return '<p><b>'+o.k+'</b> '+esc(o.txt)+'</p>'; }).join('')+'</div>';
  s2.people.forEach(function(pe,i){ var id=p.r2+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span><b>'+esc(pe.name)+'</b> \u2014 '+esc(pe.desc)+'</p>'+
       '<select data-q="'+id+'"><option value="">\u2014 choose \u2014</option>'+
       s2.options.map(function(o,k){ return '<option value="'+k+'"'+(Number(S.answers[id])===k?' selected':'')+'>'+o.k+'</option>'; }).join('')+
       '</select>'+feedback(id)+'</div>'; });
  h+='</div>';

  /* Part 3 */
  var s3=findSet('r3',p.r3);
  h+='<div class="card">'+partHead('Part 3','5 questions','Read the text and choose the correct answer.')+
     '<div class="passage"><p><b>'+esc(s3.title)+'</b></p>'+paras(s3.passage)+'</div>';
  s3.items.forEach(function(it,i){ h+=qBlock(p.r3+'_'+i,it.q,it.o); });
  h+='</div>';

  /* Part 4 */
  var s4=findSet('r4',p.r4);
  var body=esc(s4.passage).replace(/\((\d)\) ___/g,function(m,n){ var id=p.r4+'_'+(Number(n)-1);
    return '('+n+') <select class="inl" data-q="'+id+'"><option value="">\u2014</option>'+
      s4.sentences.map(function(o,k){ return '<option value="'+k+'"'+(Number(S.answers[id])===k?' selected':'')+'>'+o.k+'</option>'; }).join('')+'</select>'; });
  h+='<div class="card">'+partHead('Part 4','5 questions','Five sentences have been removed. Choose the sentence that fits each gap.')+
     '<div class="passage">'+s4.sentences.map(function(o){ return '<p><b>'+o.k+'</b> '+esc(o.txt)+'</p>'; }).join('')+'</div>'+
     '<div class="passage"><p><b>'+esc(s4.title)+'</b></p><p>'+body.replace(/\n\n/g,'</p><p>').replace(/\n/g,'<br>')+'</p></div>';
  s4.answer.forEach(function(_,i){ h+=feedback(p.r4+'_'+i); });
  h+='</div>';

  /* Part 5 */
  var s5=findSet('r5',p.r5);
  h+='<div class="card">'+partHead('Part 5','6 questions','Read the text and choose the best word for each gap.')+
     '<div class="passage"><p><b>'+esc(s5.title)+'</b></p>'+paras(s5.passage)+'</div>';
  s5.items.forEach(function(it,i){ h+=qBlock(p.r5+'_'+i,it.q,it.o); });
  h+='</div>';

  /* Part 6 */
  var s6=findSet('r6',p.r6);
  h+='<div class="card">'+partHead('Part 6','6 questions','Write ONE word for each gap.')+
     '<div class="passage"><p><b>'+esc(s6.title)+'</b></p>'+paras(s6.passage)+'</div>';
  s6.items.forEach(function(it,i){ var id=p.r6+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       '<input class="gap" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'">'+feedback(id)+'</div>'; });
  h+='</div>';

  h+='<div class="card"><button class="btn" id="subR">\u4ea4\u5377\uff08Reading\uff09</button>'+
     '<button class="btn ghost" id="rstR" style="margin-left:8px">\u91cd\u505a</button></div>';
  return h;
}

function listeningView(){
  var p=S.paper,h='';
  h+='<div class="card"><h1>Listening</h1><p class="muted">4 parts \u00b7 25 questions \u00b7 about 30 minutes \u00b7 \u6bcf\u6bb5\u53ef\u91cd\u807d</p></div>';
  h+='<div class="card">'+partHead('Part 1','7 questions','For each question, choose the correct picture. (This site describes the three pictures in words.)');
  p.l1.forEach(function(id){ var g=findItem('l1',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(g.q)+'</p>'+
       '<audio controls preload="none" src="'+esc(g.audio)+'"></audio>'+
       g.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+
       '<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+g.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>'; });
  h+='</div>';

  h+='<div class="card">'+partHead('Part 2','6 questions','Listen and choose the correct answer.');
  p.l2.forEach(function(id){ var g=findItem('l2',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(g.q)+'</p>'+
       '<audio controls preload="none" src="'+esc(g.audio)+'"></audio>'+
       g.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+
       '<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+g.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>'; });
  h+='</div>';

  var s3=findSet('l3',p.l3);
  h+='<div class="card">'+partHead('Part 3','6 questions','Listen to the talk and complete the notes. Write ONE or TWO words.')+
     '<audio controls preload="none" src="'+esc(s3.audio)+'"></audio>'+
     '<div class="passage">'+paras(s3.passage)+'</div>';
  s3.items.forEach(function(it,i){ var id=p.l3+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       '<input class="gap" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'">'+feedback(id)+'</div>'; });
  h+='<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+s3.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>';

  var s4=findSet('l4',p.l4);
  h+='<div class="card">'+partHead('Part 4','6 questions','Listen to the interview and choose the correct answer.')+
     '<audio controls preload="none" src="'+esc(s4.audio)+'"></audio>';
  s4.items.forEach(function(it,i){ h+=qBlock(p.l4+'_'+i,it.q,it.o); });
  h+='<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+s4.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>';

  h+='<div class="card"><button class="btn" id="subL">\u4ea4\u5377\uff08Listening\uff09</button>'+
     '<button class="btn ghost" id="rstL" style="margin-left:8px">\u91cd\u505a</button></div>';
  return h;
}

function writingView(){
  var h='<div class="card"><h1>Writing</h1><p class="muted">2 parts \u00b7 about 100 words each \u00b7 45 minutes</p></div>';
  BANK.writing.forEach(function(w,i){
    h+='<div class="card">'+partHead(w.part,i===0?'email':'article or story',w.task_zh)+
       '<p>'+esc(w.task_en||'')+'</p>'+
       (w.notes? '<div class="passage">'+w.notes.map(function(no){return '<div>• '+esc(no)+'</div>';}).join('')+'</div>' : '')+
       '<textarea data-w="'+esc(w.part)+'" placeholder="Write your answer here\u2026">'+esc(S.writing[w.part]||'')+'</textarea>'+
       '<div class="wc" data-wc="'+esc(w.part)+'">0 words</div>'+
       '<div class="row"><button class="btn ghost" data-wrec="'+esc(w.part)+'">\u8a18\u9304\u9019\u7bc7\uff08\u5b58\u9032\u4f5c\u7b54\u7d00\u9304\uff09</button></div>'+
       '<details><summary>\u770b\u7bc4\u6587\uff08\u5148\u81ea\u5df1\u5beb\u5b8c\u518d\u770b\uff09</summary><div class="transcript">'+paras(w.sample)+'</div>'+
       '<h3>\u81ea\u6211\u6aa2\u67e5</h3>'+w.checklist.map(function(c){ return '<div class="chk">\u2610 '+esc(c)+'</div>'; }).join('')+
       '</details></div>';
  });
  return h;
}

function historyView(){
  var log=loadLog();
  var h='<div class="card"><h1>\u4f5c\u7b54\u7d00\u9304</h1>'+
        '<p class="muted">\u6bcf\u6b21\u4ea4\u5377\u81ea\u52d5\u5b58\u4e00\u7b46\uff08\u9019\u53f0\u88dd\u7f6e\u7684\u700f\u89bd\u5668\uff0c\u4e0a\u9650 300 \u7b46\uff09\u3002\u9ede\u65e5\u671f\u53ef\u770b\u7576\u6b21\u6bcf\u4e00\u984c\u4f60\u5beb\u4ec0\u9ebc\u3001\u6b63\u89e3\u662f\u4ec0\u9ebc\u3001\u70ba\u4ec0\u9ebc\u3002</p>';
  if(!log.length){ h+='<p class="muted">\u9084\u6c92\u6709\u7d00\u9304\u3002\u53bb Reading \u6216 Listening \u4ea4\u4e00\u6b21\u5377\u5c31\u6703\u51fa\u73fe\u3002</p>'; }
  else {
    var agg={};
    log.forEach(function(a){ if(a.score!=null){ agg[a.sec]=agg[a.sec]||[]; agg[a.sec].push(a.score/a.total); } });
    var avg=Object.keys(agg).map(function(k){ var m=agg[k].reduce(function(x,y){return x+y;},0)/agg[k].length;
      return '<div><b>'+k+'</b> \u5e73\u5747 '+Math.round(m*100)+'%</div>'; }).join(' \u00b7 ');
    if(avg) h+='<p class="muted">'+avg+'</p>';
    h+='<div class="row"><button class="btn ghost" id="expLog">\u532f\u51fa JSON</button><button class="btn grey" id="clrLog">\u6e05\u9664\u5168\u90e8</button></div>';
    h+='<table><tr><th>\u6642\u9593</th><th>\u9805\u76ee</th><th>\u7d50\u679c</th><th>\u7528\u6642</th></tr>';
    log.forEach(function(a){
      var res=a.score!=null? a.score+'/'+a.total : (a.words+' words');
      h+='<tr><td><a href="javascript:void 0" data-att="'+a.id+'" style="color:#9fc0ff;font-weight:700">'+fmtDate(a.ts)+'</a></td>'+
         '<td>'+secName(a.sec)+(a.part?' \u00b7 '+esc(a.part):'')+'</td><td><b>'+res+'</b></td>'+
         '<td class="muted">'+(a.dur?Math.round(a.dur/60)+' \u5206':'\u2014')+'</td></tr>';
    });
    h+='</table>';
  }
  h+='</div>';
  return h;
}
function secName(s){ return s==='reading'?'Reading':s==='listening'?'Listening':'Writing'; }
function fmtDate(iso){ var d=new Date(iso);
  return (d.getMonth()+1)+'/'+d.getDate()+' '+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2); }

function attemptView(){
  var a=ATT;
  if(!a) return '<div class="card"><p>\u627e\u4e0d\u5230\u9019\u7b46\u7d00\u9304\u3002</p><button class="btn ghost" data-go="history">\u56de\u5217\u8868</button></div>';
  var h='<div class="card"><h1>'+secName(a.sec)+(a.part?' \u00b7 '+esc(a.part):'')+'</h1>'+
        '<p class="muted">'+new Date(a.ts).toLocaleString('zh-TW')+(a.dur?' \u00b7 \u7528\u6642 '+Math.round(a.dur/60)+' \u5206':'')+'</p>';
  if(a.score!=null){
    h+='<div class="score"><div><div class="big">'+a.score+' / '+a.total+'</div><div class="muted">'+secName(a.sec)+'</div></div>'+
       '<div><b>\u7d04 '+band(a.score,a.total,a.sec)+'</b><div class="muted">\u63db\u7b97\u50c5\u4f9b\u53c3\u8003</div></div></div>';
  } else {
    h+='<div class="score"><div><div class="big">'+a.words+'</div><div class="muted">words</div></div>'+
       '<div><b>'+(a.words<80?'\u504f\u77ed\uff08\u5b98\u65b9\u7d04 100 \u5b57\uff09':(a.words>120?'\u504f\u9577':'\u63a5\u8fd1 100 \u5b57'))+'</b></div></div>';
  }
  h+='<div class="row"><button class="btn grey" data-go="history">\u56de\u5217\u8868</button><button class="btn grey" data-del="'+a.id+'">\u522a\u9664\u9019\u7b46</button></div></div>';

  if(a.sec==='writing'){
    h+='<div class="card"><h2>\u4f60\u5beb\u7684</h2><div class="transcript">'+paras(a.text||'\uff08\u7a7a\u767d\uff09')+'</div>';
    var w=null; BANK.writing.forEach(function(x){ if(x.part===a.part) w=x; });
    if(w){ h+='<h3>\u7bc4\u6587</h3><div class="transcript">'+paras(w.sample)+'</div>';
      h+='<h3>\u81ea\u6211\u6aa2\u67e5</h3>'+w.checklist.map(function(c){ return '<div class="chk">\u2610 '+esc(c)+'</div>'; }).join(''); }
    return h+'</div>';
  }

  var ids=a.ids||[], wrong=ids.filter(function(id){ return !checkVal(id,a.answers[id]); }).length;
  var seenS={}, srcH='';
  ids.forEach(function(id,ix){ var sid=setIdOf(id); if(seenS[sid]) return; seenS[sid]=1; var sx=findSrc(sid); if(sx && sid.indexOf('_')<0) sx.label=sx.label+' · Q'+(ix+1);
    if(sx) srcH+='<details class="src" open><summary>'+esc(sx.label)+'</summary><div class="transcript">'+sx.html+'</div></details>'; });
  if(srcH) h+='<div class="card"><h2>\u539f\u6587\u8207\u984c\u76ee</h2><p class="muted">\u6aa2\u8a0e\u6642\u53ef\u4ee5\u76f4\u63a5\u5c0d\u7167\u539f\u6587\uff1b\u9ede\u6a19\u984c\u53ef\u6536\u8d77\u3002</p>'+srcH+'</div>';
  h+='<div class="card"><h2>\u9010\u984c\u6aa2\u8a0e</h2><p class="muted">\u7b54\u5c0d '+(ids.length-wrong)+' \u984c\u3001\u7b54\u932f '+wrong+' \u984c\uff08\u542b\u672a\u4f5c\u7b54\uff09\u3002</p>'+
     '<div class="row"><button class="btn ghost" id="wonly">'+(WONLY?'\u770b\u5168\u90e8\u984c\u76ee':'\u53ea\u770b\u932f\u7684')+'</button></div>';
  ids.forEach(function(id,i){
    var Q=IDX[id]; if(!Q) return;
    var ok=checkVal(id,a.answers[id]);
    if(WONLY&&ok) return;
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(Q.q)+'</p>'+optsHtml(id,a.answers[id])+
       '<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'\u2714 \u4f60\u7684\u7b54\u6848\uff1a'+esc(ansText(id,a.answers[id]))
         :'\u2718 \u4f60\u7684\u7b54\u6848\uff1a'+esc(ansText(id,a.answers[id]))+'<br>\u6b63\u89e3\uff1a<span class="key">'+esc(keyText(id))+'</span>')+
       '<br>'+esc(Q.why)+'</div></div>';
  });
  return h+'</div>';
}

function homeView(){
  var log=loadLog().slice(0,3);
  var seen=loadSeen();
  var h='<div class="card"><h1>PET \u5168\u771f\u6a21\u64ec\u8003</h1>'+
        '<p class="muted">\u4f9d Cambridge B1 Preliminary\uff082020\uff09\u5b98\u65b9\u683c\u5f0f\u3002\u6bcf\u6b21\u90fd\u6703\u5f9e\u984c\u5eab\u91cd\u65b0\u62bd\u4e00\u4efd\uff1a\u9019\u6b21\u62bd\u5230\u7684\u9577\u6587\u3001\u5c0d\u8a71\u3001\u55ae\u5b57\u7a7a\u683c\u90fd\u8ddf\u4e0a\u6b21\u4e0d\u4e00\u6a23\u3002</p>'+
        '<table><tr><th>Paper</th><th>Parts</th><th>\u984c\u6578</th><th>\u6642\u9593</th></tr>'+
        '<tr><td>Reading</td><td>6</td><td>32</td><td>45 min</td></tr>'+
        '<tr><td>Writing</td><td>2</td><td>2 \u7bc7</td><td>45 min</td></tr>'+
        '<tr><td>Listening</td><td>4</td><td>25</td><td>~30 min</td></tr></table>'+
        '<div class="row"><button class="btn" data-go="reading">\u958b\u59cb Reading</button>'+
        '<button class="btn ghost" data-go="writing">Writing</button>'+
        '<button class="btn ghost" data-go="listening">Listening</button></div>'+
        '<div class="row"><button class="btn grey" id="newP">\u63db\u4e00\u4efd\u65b0\u984c\uff08\u62bd\u65b0\u7d44\u5408\uff09</button></div>'+
        '<p class="muted" id="pstat"></p></div>'+
        '<div class="card"><h2>\u4f5c\u7b54\u7d00\u9304</h2><div id="scores" class="muted">\u5c1a\u672a\u4ea4\u5377</div>'+
        '<button class="btn ghost" data-go="history">\u770b\u5168\u90e8\u7d00\u9304</button></div>';
  return h;
}
function scoreBox(sec){
  var s=0; ORDER[sec].forEach(function(id){ if(checkVal(id,S.answers[id])) s++; });
  return '<div class="card"><h2>\u6210\u7e3e</h2><div class="score"><div><div class="big">'+s+' / '+ORDER[sec].length+'</div>'+
         '<div class="muted">'+secName(sec)+'</div></div><div><b>\u7d04 '+band(s,ORDER[sec].length,sec)+'</b>'+
         '<div class="muted">\u63db\u7b97\u50c5\u4f9b\u53c3\u8003\uff0c\u975e\u5b98\u65b9\u6210\u7e3e</div></div></div></div>';
}
function doSubmit(sec){
  S.submitted[sec]=true; save();
  recordAttempt(sec);
  var ids=ORDER[sec]||[], got=ids.filter(function(id){ return checkVal(id,S.answers[id]); }).length;
  var mins=S.startedAt[sec]? Math.max(1,Math.round((Date.now()-S.startedAt[sec])/60000)) : 0;
  pingDone(sec,got,ids.length,mins);
  render();
  var b=document.getElementById('scoreTop'); if(b) b.scrollIntoView({behavior:'smooth',block:'start'});
}
function startTimer(){
  if(timerId) clearInterval(timerId);
  var el=document.getElementById('rtimer'); if(!el) return;
  if(!S.startedAt.reading) S.startedAt.reading=Date.now();
  function tick(){
    var left=45*60-Math.floor((Date.now()-S.startedAt.reading)/1000); if(left<0) left=0;
    var m=Math.floor(left/60), s=left%60;
    el.textContent=(m<10?'0':'')+m+':'+(s<10?'0':'')+s;
  }
  tick(); timerId=setInterval(tick,1000);
}

function render(){
  var app=document.getElementById('app');
  if(view==='home') app.innerHTML=homeView();
  else if(view==='reading') app.innerHTML=readingView();
  else if(view==='listening') app.innerHTML=listeningView();
  else if(view==='writing') app.innerHTML=writingView();
  else if(view==='history') app.innerHTML=historyView();
  else app.innerHTML=attemptView();

  document.getElementById('tabs').innerHTML=['home','reading','writing','listening','history'].map(function(v){
    var label={home:'\u9996\u9801',reading:'Reading',writing:'Writing',listening:'Listening',history:'\u7d00\u9304'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('');

  if(view==='reading'||view==='listening'){
    var sec=view;
    if(!S.startedAt[sec]) { S.startedAt[sec]=Date.now(); save(); }
    if(S.submitted[sec]){
      var box=document.createElement('div'); box.id='scoreTop';
      box.innerHTML=scoreBox(sec)+
        '<div class="row" style="margin:-6px 0 0"><button class="btn ghost" data-reveal="'+sec+'">'+
        (S.reveal[sec]?'\u96b1\u85cf\u7b54\u6848\u8207\u89e3\u6790':'\u986f\u793a\u7b54\u6848\u8207\u89e3\u6790')+'</button>'+
        '<button class="btn ghost" id="newAfter">\u63db\u4e00\u4efd\u65b0\u984c</button>'+
        '<button class="btn ghost" data-go="history">\u770b\u6210\u7e3e\u7d00\u9304</button></div>'+
        '<p class="muted" style="margin:6px 0 0">\u2713 \u5df2\u5b58\u9032\u4f5c\u7b54\u7d00\u9304\u3002\u7b54\u6848\u9810\u8a2d\u96b1\u85cf\uff0c\u8981\u5c0d\u7b54\u6848\u518d\u6309\u4e0a\u9762\u90a3\u9846\u3002</p>';
      app.insertBefore(box,app.firstChild.nextSibling);
      var na=document.getElementById('newAfter');
      if(na) na.onclick=function(){ newPaper(); view='home'; render(); window.scrollTo(0,0); };
    }
    var btn=document.getElementById(sec==='reading'?'subR':'subL');
    if(btn) btn.onclick=function(){ doSubmit(sec); };
    var rst=document.getElementById(sec==='reading'?'rstR':'rstL');
    if(rst) rst.onclick=function(){
      ORDER[sec].forEach(function(id){ delete S.answers[id]; });
      S.submitted[sec]=false; S.reveal[sec]=false; S.startedAt[sec]=Date.now(); save(); render();
    };
  }
  if(view==='reading') startTimer();
  if(view==='writing'){
    document.querySelectorAll('textarea[data-w]').forEach(function(ta){
      var part=ta.getAttribute('data-w');
      var wc=document.querySelector('[data-wc="'+part+'"]');
      function upd(){ var n=(ta.value.trim().match(/\S+/g)||[]).length; if(wc) wc.textContent=n+' words'+(n<80?' \u00b7 \u592a\u77ed':(n>120?' \u00b7 \u504f\u9577':'')); }
      ta.addEventListener('input',function(){ S.writing[part]=ta.value; save(); upd(); });
      upd();
    });
  }
  var np=document.getElementById('newP');
  if(np) np.onclick=function(){ newPaper(); render(); window.scrollTo(0,0); };
  var ps=document.getElementById('pstat');
  if(ps) ps.textContent='\u9019\u4efd\u8a66\u5377\u7d44\u5408\uff1a#'+S.paper.seed+'\uff08Reading \u9577\u6587 '+S.paper.r3.replace('r3x','')+' / '+S.paper.r4.replace('r4x','')+'\uff09';
  if(view==='history'){
    var exp=document.getElementById('expLog');
    if(exp) exp.onclick=function(){
      var blob=new Blob([JSON.stringify(loadLog(),null,2)],{type:'application/json'});
      var a2=document.createElement('a'); a2.href=URL.createObjectURL(blob);
      a2.download='pet-attempts-'+new Date().toISOString().slice(0,10)+'.json';
      document.body.appendChild(a2); a2.click(); a2.remove();
    };
    var clr=document.getElementById('clrLog');
    if(clr) clr.onclick=function(){ if(confirm('\u6e05\u9664\u5168\u90e8\u4f5c\u7b54\u7d00\u9304\uff1f\uff08\u4e0d\u80fd\u5fa9\u539f\uff09')){ saveLog([]); render(); } };
  }
  if(view==='attempt'){
    var wo=document.getElementById('wonly');
    if(wo) wo.onclick=function(){ WONLY=!WONLY; render(); };
  }
  var sc=document.getElementById('scores');
  if(sc){
    var lg=loadLog().slice(0,3);
    sc.innerHTML=lg.length? lg.map(function(a){ return '<div style="padding:3px 0">'+fmtDate(a.ts)+' \u00b7 '+secName(a.sec)+(a.part?' '+esc(a.part):'')+
      ' \u00b7 <b>'+(a.score!=null? a.score+'/'+a.total : a.words+' words')+'</b></div>'; }).join('') : '\u5c1a\u672a\u4ea4\u5377';
  }
}

document.addEventListener('click',function(e){
  var go=e.target.closest('[data-go]');
  if(go){ view=go.getAttribute('data-go'); if(view!=='attempt') ATT=null; WONLY=false; render(); window.scrollTo(0,0); return; }
  var rv=e.target.closest('[data-reveal]');
  if(rv){ var s2=rv.getAttribute('data-reveal'); S.reveal[s2]=!S.reveal[s2]; render(); return; }
  var at=e.target.closest('[data-att]');
  if(at){ var aid=Number(at.getAttribute('data-att'));
    var f=loadLog().filter(function(x){return x.id===aid;})[0];
    if(f){ ATT=f; WONLY=false; view='attempt'; render(); window.scrollTo(0,0); } return; }
  var dl=e.target.closest('[data-del]');
  if(dl){ if(confirm('\u522a\u9664\u9019\u7b46\u7d00\u9304\uff1f')){ var did=Number(dl.getAttribute('data-del'));
      saveLog(loadLog().filter(function(x){return x.id!==did;})); ATT=null; view='history'; render(); } return; }
  var wr=e.target.closest('[data-wrec]');
  if(wr){ var part=wr.getAttribute('data-wrec'); var ta=document.querySelector('textarea[data-w="'+part+'"]');
    ATT=recordWriting(part,ta?ta.value:''); WONLY=false; view='attempt'; render(); window.scrollTo(0,0); return; }
  var lab=e.target.closest('label.opt');
  if(lab){ var q=lab.getAttribute('data-q'); S.answers[q]=Number(lab.getAttribute('data-v')); save();
    lab.parentNode.querySelectorAll('label.opt').forEach(function(l){ l.classList.remove('sel'); });
    lab.classList.add('sel'); return; }
});
document.addEventListener('change',function(e){
  var t=e.target;
  if(t.hasAttribute&&t.hasAttribute('data-q')&&(t.tagName==='SELECT'||t.classList.contains('gap'))){
    var v=t.value; S.answers[t.getAttribute('data-q')]= (t.tagName==='SELECT'&&v!=='')? Number(v) : v; save();
  }
});
document.addEventListener('input',function(e){
  var t=e.target;
  if(t.classList&&t.classList.contains('gap')){ S.answers[t.getAttribute('data-q')]=t.value; save(); }
});
render();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
