# -*- coding: utf-8 -*-
"""產生 PET 全真模擬考頁面 exam.html + 聽力音檔。

用法：
  ~/.venvs/tts/Scripts/python.exe tools/build_exam.py --audio   # 產生音檔並輸出頁面
  python tools/build_exam.py                                   # 只輸出頁面
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AUDIO_DIR = os.path.join(ROOT, "audio")
sys.path.insert(0, HERE)

from exam_content import READING, LISTENING, WRITING  # noqa: E402

SR = 24000
SIL_MS = 300


def sh(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if p.returncode != 0:
        raise RuntimeError(" ".join(cmd) + "\n" + p.stderr[-800:])
    return p.stdout


def tts(text, out, male=False):
    from gtts import gTTS
    raw = out + ".raw.mp3"
    gTTS(text=text, lang="en", tld="co.uk", slow=False).save(raw)
    if male:
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", raw,
            "-af", "asetrate=%d*0.88,aresample=%d,atempo=1.1364" % (SR, SR),
            "-ar", str(SR), "-ac", "1", "-b:a", "48k", out])
        os.remove(raw)
    else:
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", raw,
            "-ar", str(SR), "-ac", "1", "-b:a", "48k", out])
        os.remove(raw)


def make_silence(path):
    if os.path.exists(path):
        return
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
        "anullsrc=r=%d:cl=mono" % SR, "-t", "%.2f" % (SIL_MS / 1000.0),
        "-c:a", "libmp3lame", "-ar", str(SR), "-ac", "1", "-b:a", "48k", path])


def build_one(script, out_path):
    """script = [[speaker, text], ...] → 串成一條 mp3"""
    tmp = tempfile.mkdtemp(prefix="pet_")
    sil = os.path.join(tmp, "sil.mp3")
    make_silence(sil)
    files = []
    for i, (spk, text) in enumerate(script):
        f = os.path.join(tmp, "t%02d.mp3" % i)
        tts(text, f, male=(spk == "M"))
        files += [f, sil]
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w", encoding="utf-8") as fh:
        for f in files:
            fh.write("file '%s'\n" % f.replace("\\", "/"))
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
        "-i", lst, "-c:a", "libmp3lame", "-ar", str(SR), "-ac", "1", "-b:a", "48k", out_path])
    for f in files:
        if os.path.exists(f):
            os.remove(f)
    os.remove(lst)


def audio_jobs():
    jobs = []
    for p in LISTENING:
        if p.get("groups"):
            for g in p["groups"]:
                jobs.append((g["audio"], g["script"]))
        elif p.get("audio"):
            jobs.append((p["audio"], p["script"]))
    return jobs


def gen_audio(force=False):
    os.makedirs(AUDIO_DIR, exist_ok=True)
    for rel, script in audio_jobs():
        out = os.path.join(ROOT, rel.replace("/", os.sep))
        if os.path.exists(out) and not force:
            print("skip", rel)
            continue
        print("tts", rel, "(%d turns)" % len(script))
        build_one(script, out)


TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PET 全真模擬考 · B1 Preliminary</title>
<style>
:root{--bg:#f6f7fb;--card:#fff;--ink:#1b2330;--muted:#68738a;--line:#e3e7f0;
      --brand:#4f46e5;--brand2:#0ea5a4;--ok:#0f9d58;--bad:#d93025;--warn:#b45309}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
     font:16px/1.65 -apple-system,"Segoe UI",system-ui,"Noto Sans TC","Microsoft JhengHei",sans-serif}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);
       border-bottom:1px solid var(--line)}
.hw{max-width:860px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:.02em}
.brand span{color:var(--brand)}
.spacer{flex:1}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tabs button{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:999px;
             padding:7px 14px;font-size:14px;font-weight:600;cursor:pointer}
.tabs button.on{background:var(--brand);border-color:var(--brand);color:#fff}
main{max-width:860px;margin:0 auto;padding:18px 16px 80px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 18px 16px;
      margin:0 0 16px;box-shadow:0 1px 2px rgba(16,24,40,.04)}
h1{font-size:22px;margin:6px 0 6px}
h2{font-size:17px;margin:0 0 6px}
h3{font-size:15px;margin:18px 0 6px}
.part{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:0 0 4px}
.part b{font-size:18px;color:var(--brand)}
.tag{font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:2px 9px}
.muted{color:var(--muted);font-size:14px}
.lead{background:#f2f3f9;border-radius:12px;padding:10px 12px;margin:10px 0 14px;font-size:14px}
.passage{background:#fbfbfe;border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0 16px}
.passage p{margin:0 0 12px}
.passage p:last-child{margin-bottom:0}
.notice{white-space:pre-wrap;background:#fffdf3;border:1px solid #f0e3b8;border-radius:10px;
        padding:12px 14px;margin:0 0 12px;font-size:15px;line-height:1.5}
.q{border-top:1px dashed var(--line);padding:14px 0 4px;margin-top:6px}
.q:first-of-type{border-top:0}
.qn{font-weight:800;color:var(--brand);margin-right:6px}
.qt{font-weight:600;margin:0 0 8px}
label.opt{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);border-radius:10px;
          padding:9px 12px;margin:6px 0;cursor:pointer;background:#fff;font-size:15px}
label.opt:hover{border-color:#c7cbf0}
label.opt input{margin-top:3px;flex:0 0 auto}
label.opt.sel{border-color:var(--brand);background:#f3f2ff}
label.opt.ok{border-color:#b7e1c4;background:#effaf2}
label.opt.bad{border-color:#f2c0bd;background:#fdf1f0}
.row{display:flex;gap:10px;align-items:center;margin:8px 0;flex-wrap:wrap}
.person{flex:1 1 240px;font-size:15px}
.person b{color:var(--brand)}
select,input[type=text]{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:9px;background:#fff}
select:focus,input[type=text]:focus{outline:2px solid #cfcdfa;border-color:var(--brand)}
select.inl{display:inline-block;margin:0 4px;padding:2px 6px;vertical-align:baseline;font-size:14px}
input.inl{display:inline-block;width:6.5em;margin:0 4px;padding:2px 8px;vertical-align:baseline;font-size:14px}
.optlist{background:#f7f8fc;border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:0 0 12px}
.optlist div{margin:6px 0;font-size:14.5px}
.optlist b{display:inline-block;width:1.4em;color:var(--brand)}
.audio{width:100%;margin:10px 0 4px}
.btn{display:inline-block;border:0;border-radius:12px;padding:12px 20px;font-size:15px;font-weight:700;
     background:var(--brand);color:#fff;cursor:pointer;margin:8px 8px 0 0}
.btn.ghost{background:#fff;color:var(--brand);border:1px solid #cfcdfa}
.btn.grey{background:#eef0f6;color:var(--ink);border:1px solid var(--line)}
.btn:disabled{opacity:.55;cursor:default}
.score{display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:#eef7f6;border:1px solid #c9e9e6;
       border-radius:14px;padding:14px 16px;margin:0 0 16px}
.score .big{font-size:30px;font-weight:900;color:#0d7a78;line-height:1}
.fb{margin-top:8px;border-left:3px solid var(--brand);background:#f8f8ff;padding:8px 10px;border-radius:0 8px 8px 0;
    font-size:14px;color:#333c50}
.fb.ok{border-color:var(--ok);background:#f2fbf5}
.fb.bad{border-color:var(--bad);background:#fdf3f2}
.key{font-weight:700;color:var(--ok)}
.transcript{white-space:pre-wrap;font-size:14px;background:#f7f8fc;border:1px dashed var(--line);
            border-radius:10px;padding:12px 14px;margin-top:10px}
textarea{width:100%;min-height:190px;font:inherit;padding:12px;border:1px solid var(--line);border-radius:12px;resize:vertical}
.wc{font-size:13px;color:var(--muted)}
.chk{font-size:14px;margin:6px 0}
.chk b{color:var(--brand)}
.timer{font-variant-numeric:tabular-nums;font-weight:800;color:var(--brand);border:1px solid #cfcdfa;
       border-radius:999px;padding:5px 12px;font-size:14px;background:#f3f2ff}
.timer.warn{color:#b45309;border-color:#f0d5a8;background:#fff7ea}
details summary{cursor:pointer;font-weight:600;color:var(--brand);margin:10px 0 4px}
.hide{display:none!important}
footer{max-width:860px;margin:0 auto;padding:0 16px 40px;color:var(--muted);font-size:12.5px}
@media(max-width:520px){h1{font-size:20px}.card{padding:14px}.btn{width:100%;margin-right:0}}
</style>
</head>
<body>
<header>
  <div class="hw">
    <div class="brand">PET <span>全真模擬考</span></div>
    <div class="spacer"></div>
    <div class="tabs" id="tabs"></div>
  </div>
</header>
<main id="app"></main>
<footer>
  依 Cambridge B1 Preliminary（2020 修訂版）格式製作：Reading 6 parts / 32 題 / 45 分鐘、Writing 2 parts / 45 分鐘、
  Listening 4 parts / 25 題 / 約 30 分鐘（含 6 分鐘填答）。分數換算僅供參考，非官方成績。
</footer>

<script>
var DATA = __DATA__;
</script>
<script>
(function(){
"use strict";
var RD = DATA.reading, LS = DATA.listening, WR = DATA.writing;
var STORE = 'pet_exam_v1';
var S = {answers:{}, submitted:{reading:false, listening:false}, started:{}};
var REVEAL = {reading:false, listening:false};   /* 交卷後要不要顯示答案，預設 false */
try{ var saved = JSON.parse(localStorage.getItem(STORE)||'{}'); if(saved.answers)S.answers=saved.answers;
     if(saved.submitted)S.submitted=saved.submitted; if(saved.writing)S.writing=saved.writing; }catch(e){}

function save(){ try{ localStorage.setItem(STORE, JSON.stringify(S)); }catch(e){} }
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
function paras(s){ return esc(s).split('\n\n').map(function(p){ return '<p>'+p.replace(/\n/g,'<br>')+'</p>'; }).join(''); }

/* ---- 題號與答案表 ---- */
var KEY = {}, ORDER = {reading:[], listening:[]};
(function(){
  var n=0, m=0;
  RD.forEach(function(p){
    if(p.type==='mc'||p.type==='mc_passage'||p.type==='mccloze'){
      p.items.forEach(function(it){ var id='r'+(++n); ORDER.reading.push(id); KEY[id]={kind:'mc',ans:it.a,why:it.why}; });
    } else if(p.type==='match'){
      p.people.forEach(function(pe,i){ var id='r'+(++n); ORDER.reading.push(id); KEY[id]={kind:'letter',ans:p.answer[i],why:p.why[i]}; });
    } else if(p.type==='gapped'){
      p.answer.forEach(function(a,i){ var id='r'+(++n); ORDER.reading.push(id); KEY[id]={kind:'letter',ans:a,why:p.why[i]}; });
    } else if(p.type==='opencloze'){
      p.items.forEach(function(it){ var id='r'+(++n); ORDER.reading.push(id); KEY[id]={kind:'word',ans:it.accept,why:it.why}; });
    }
  });
  LS.forEach(function(p){
    if(p.groups){ p.groups.forEach(function(g){ g.items.forEach(function(it){ var id='l'+(++m); ORDER.listening.push(id); KEY[id]={kind:'mc',ans:it.a,why:it.why}; }); }); }
    else if(p.type==='gapfill'){ p.items.forEach(function(it){ var id='l'+(++m); ORDER.listening.push(id); KEY[id]={kind:'word',ans:it.accept,why:it.why}; }); }
    else { p.items.forEach(function(it){ var id='l'+(++m); ORDER.listening.push(id); KEY[id]={kind:'mc',ans:it.a,why:it.why}; }); }
  });
})();

/* ---- 題目索引（給作答紀錄複習用）---- */
var QIDX = {};
(function(){
  function add(id, sec, part, q, opts, kind, ans, why){
    QIDX[id] = {id:id, sec:sec, part:part, q:q, opts:opts||null, kind:kind, ans:ans, why:why};
  }
  var n=0, m=0;
  RD.forEach(function(p){
    var part = p.part;
    if(p.type==='mc' || p.type==='mc_passage' || p.type==='mccloze'){
      p.items.forEach(function(it){ var id='r'+(++n); add(id,'reading',part,it.q,it.o,'mc',it.a,it.why); });
    } else if(p.type==='match'){
      p.people.forEach(function(pe,i){ var id='r'+(++n);
        add(id,'reading',part,pe.name+' — '+pe.desc, p.options.map(function(o){return o.k+'. '+o.txt;}),
            'letter', p.answer[i], p.why[i]); });
    } else if(p.type==='gapped'){
      p.answer.forEach(function(a,i){ var id='r'+(16+i);
        add(id,'reading',part,'Gap ('+(i+1)+')', p.sentences.map(function(o){return o.k+'. '+o.txt;}),
            'letter', a, p.why[i]); });
      n = 20;
    } else if(p.type==='opencloze'){
      p.items.forEach(function(it){ var id='r'+(++n); add(id,'reading',part,it.q,null,'word',it.accept,it.why); });
    }
  });
  LS.forEach(function(p){
    if(p.groups){
      p.groups.forEach(function(g){ g.items.forEach(function(it){ var id='l'+(++m); add(id,'listening',p.part,it.q,it.o,'mc',it.a,it.why); }); });
    } else if(p.type==='gapfill'){
      p.items.forEach(function(it,i){ var id='l'+(14+i); add(id,'listening',p.part,it.q,null,'word',it.accept,it.why); });
      m = 19;
    } else {
      p.items.forEach(function(it){ var id='l'+(++m); add(id,'listening',p.part,it.q,it.o,'mc',it.a,it.why); });
    }
  });
})();

function norm(s){
  return String(s||'').toLowerCase().trim().replace(/[’']/g,"'")
    .replace(/[.,!?;:"“”()]/g,'').replace(/\s+/g,' ');
}
function isRight(id){
  var k=KEY[id], v=S.answers[id];
  if(v===undefined||v===null||v==='') return false;
  if(k.kind==='mc') return Number(v)===k.ans;
  if(k.kind==='letter') return Number(v)===k.ans;
  return k.ans.some(function(a){ return norm(a)===norm(v); });
}
function letter(i){ return 'ABCDEFGH'[i]; }

/* 用「獨立的一組答案」判定（複習舊紀錄用） */
function checkVal(id, v){
  var Q = QIDX[id]; if(!Q) return false;
  if(v===undefined||v===null||v==='') return false;
  if(Q.kind==='word') return Q.ans.some(function(a){ return norm(a)===norm(v); });
  return Number(v)===Q.ans;
}
function ansText(id, v){
  var Q = QIDX[id];
  if(v===undefined||v===null||v==='') return '（未作答）';
  if(!Q) return String(v);
  if(Q.kind==='mc') return (Q.opts&&Q.opts[v]!==undefined) ? letter(Number(v))+'. '+Q.opts[v] : letter(Number(v));
  if(Q.kind==='letter') return (Q.opts&&Q.opts[v]!==undefined) ? Q.opts[v] : letter(Number(v));
  return String(v);
}
function keyText(id){
  var Q = QIDX[id]; if(!Q) return '';
  if(Q.kind==='word') return Q.ans.join(' / ');
  if(Q.kind==='letter') return (Q.opts&&Q.opts[Q.ans]!==undefined) ? Q.opts[Q.ans] : letter(Q.ans);
  return letter(Q.ans) + (Q.opts&&Q.opts[Q.ans]!==undefined ? '. '+Q.opts[Q.ans] : '');
}

/* ---- 共用元件 ---- */
function partHead(p, count){
  return '<div class="part"><b>'+esc(p.part)+'</b><span class="tag">'+esc(count)+'</span></div>'
       + '<div class="lead">'+esc(p.lead_en||'')+(p.lead_zh?'<br><span class="muted">'+esc(p.lead_zh)+'</span>':'')+'</div>';
}
function opts(id, list, ansIdx, multi){
  var h='';
  list.forEach(function(t,i){
    var sel = String(S.answers[id])===String(i) ? ' sel':'';
    h += '<label class="opt'+sel+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'" value="'+i+'"'
       + (String(S.answers[id])===String(i)?' checked':'') + '><span>'
       + (multi? '<b style="color:#4f46e5">'+letter(i)+'</b> ' : '') + esc(t) + '</span></label>';
  });
  return h;
}
function feedback(id){
  var sec = String(id).charAt(0)==='r' ? 'reading' : 'listening';
  if(!S.submitted[sec] || !REVEAL[sec]) return '';  /* 交卷後預設不顯示答案，要自己按「顯示答案」 */
  var k=KEY[id]; if(!k) return '';
  var ok=isRight(id);
  var keyTxt = k.kind==='word' ? k.ans[0] : (k.kind==='mc' ? letter(k.ans) : letter(k.ans));
  return '<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'✔ ':'✘ 正解：<span class="key">'+esc(keyTxt)+'</span> · ')+esc(k.why)+'</div>';
}
function qBlock(id, qText, list, ansIdx){
  return '<div class="q"><p class="qt"><span class="qn">'+id.replace(/[rl]/,'')+'</span>'+esc(qText)+'</p>'
       + opts(id, list, ansIdx) + feedback(id) + '</div>';
}

/* ---- Reading ---- */
function readPart(p){
  var h = partHead(p, p.minutes||'');
  if(p.type==='mc'){
    p.items.forEach(function(it){ var id=nextId('reading');
      h += '<div class="q"><div class="notice">'+esc(it.text)+'</div><p class="qt"><span class="qn">'+id.slice(1)+'</span>'+esc(it.q)+'</p>'
         + opts(id, it.o) + feedback(id) + '</div>';
    });
  } else if(p.type==='match'){
    h += '<div class="optlist">' + p.options.map(function(o){ return '<div><b>'+o.k+'</b>'+esc(o.txt)+'</div>'; }).join('') + '</div>';
    p.people.forEach(function(pe){ var id=nextId('reading');
      var sel = '<select data-q="'+id+'"><option value="">—</option>'
        + p.options.map(function(o,i){ return '<option value="'+i+'"'+(String(S.answers[id])===String(i)?' selected':'')+'>'+o.k+'</option>'; }).join('')
        + '</select>';
      h += '<div class="row"><div class="person"><span class="qn">'+id.slice(1)+'</span><b>'+esc(pe.name)+'</b> '+esc(pe.desc)+'</div>'+sel+'</div>'
         + feedback(id);
    });
  } else if(p.type==='mc_passage'){
    h += '<div class="passage"><p><b>'+esc(p.title)+'</b></p>'+paras(p.passage)+'</div>';
    p.items.forEach(function(it){ var id=nextId('reading'); h += qBlock(id, it.q, it.o); });
  } else if(p.type==='gapped'){
    h += '<div class="optlist">' + p.sentences.map(function(o){ return '<div><b>'+o.k+'</b>'+esc(o.txt)+'</div>'; }).join('') + '</div>';
    var body = paras(p.passage);
    body = body.replace(/\((\d)\) ___/g, function(m, n){
      var id = 'r' + (READ_BASE + Number(n) - 1);
      return '<select class="inl" data-q="'+id+'"><option value="">('+n+')</option>'
        + p.sentences.map(function(o,i){ return '<option value="'+i+'"'+(String(S.answers[id])===String(i)?' selected':'')+'>'+o.k+'</option>'; }).join('')
        + '</select>';
    });
    h += '<div class="passage"><p><b>'+esc(p.title)+'</b></p>'+body+'</div>';
    for(var i=0;i<p.answer.length;i++){ h += feedback('r'+(READ_BASE+i)); }
    rc = READ_BASE + p.answer.length - 1; /* 下一個 Part 從 r21 開始 */
  } else if(p.type==='mccloze'){
    h += '<div class="passage"><p><b>'+esc(p.title)+'</b></p>'+paras(p.passage)+'</div>';
    p.items.forEach(function(it,i){ var id=nextId('reading'); h += qBlock(id, it.q, it.o); });
  } else if(p.type==='opencloze'){
    var body2 = paras(p.passage).replace(/\((\d)\) ___/g, '<b style="color:#4f46e5">($1)</b> ______');
    h += '<div class="passage"><p><b>'+esc(p.title)+'</b></p>'+body2+'</div>';
    p.items.forEach(function(it){ var id=nextId('reading');
      h += '<div class="q"><p class="qt"><span class="qn">'+id.slice(1)+'</span>'+esc(it.q)+'</p>'
         + '<input type="text" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'" placeholder="one word" autocomplete="off" spellcheck="false">'
         + feedback(id) + '</div>';
    });
  }
  return h;
}
var READ_BASE = 16; /* Part 4 gaps 題號從 r16 開始 */
var rc = 0, lc = 0;
function nextId(sec){ return sec==='reading' ? 'r'+(++rc) : 'l'+(++lc); }

function readingView(){
  rc = 0;
  var h = '<div class="card"><h1>Reading · 45 分鐘 / 32 題</h1>'
        + '<p class="muted">六個 Part 依官方順序：Part 1 簡短訊息、Part 2 配對、Part 3 長文選擇、Part 4 插入句、Part 5 克漏字、Part 6 開放式填空。做完按最下面「交卷」。</p>'
        + '<div class="row"><span class="timer" id="rtimer">45:00</span><span class="muted">計時僅供參考，不會自動交卷</span></div></div>';
  RD.forEach(function(p){ h += '<div class="card">'+readPart(p)+'</div>'; });
  h += '<div class="card"><button class="btn" id="subR">交卷（Reading）</button>'
     + '<button class="btn ghost" id="rstR">清除作答</button></div>';
  return h;
}

/* ---- Listening ---- */
function listeningView(){
  lc = 0;
  var h = '<div class="card"><h1>Listening · 25 題</h1>'
        + '<p class="muted">真考每段播兩次；這裡可無限重聽。Part 1 官方是圖片題，本頁用文字描述三個選項。交卷後可看逐字稿。</p></div>';
  LS.forEach(function(p){
    var n = p.groups ? p.groups.length : p.items.length;
    h += '<div class="card">'+partHead(p, n+' question'+(n>1?'s':''));
    if(p.groups){
      p.groups.forEach(function(g){
        h += '<div class="q"><div class="row"><audio class="audio" controls preload="none" src="'+g.audio+'"></audio></div>';
        g.items.forEach(function(it){ var id=nextId('listening');
          h += '<p class="qt"><span class="qn">'+id.slice(1)+'</span>'+esc(it.q)+'</p>' + opts(id, it.o) + feedback(id);
        });
        h += '<details><summary>逐字稿</summary><div class="transcript">'
           + g.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>') + '</div></details></div>';
      });
    } else if(p.type==='gapfill'){
      h += '<audio class="audio" controls preload="none" src="'+p.audio+'"></audio>';
      var body = paras(p.passage).replace(/\((\d)\) ___/g, function(m,n){
        var id='l'+(GAP_BASE+Number(n)-1);
        return '<b style="color:#4f46e5">('+n+')</b> <input class="inl" type="text" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'" placeholder="…" autocomplete="off" spellcheck="false">';
      });
      h += '<div class="passage">'+body+'</div>';
      for(var i=0;i<p.items.length;i++){ h += '<div class="q"><p class="qt"><span class="qn">'+(GAP_BASE+i)+'</span>'+esc(p.items[i].q)+'</p>'+feedback('l'+(GAP_BASE+i))+'</div>'; }
      lc = GAP_BASE + p.items.length - 1; /* 下一個 Part 從 l20 開始 */
      h += '<details><summary>逐字稿</summary><div class="transcript">'
         + p.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>') + '</div></details>';
    } else {
      h += '<audio class="audio" controls preload="none" src="'+p.audio+'"></audio>';
      p.items.forEach(function(it){ var id=nextId('listening'); h += qBlock(id, it.q, it.o); });
      h += '<details><summary>逐字稿</summary><div class="transcript">'
         + p.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>') + '</div></details>';
    }
    h += '</div>';
  });
  h += '<div class="card"><button class="btn" id="subL">交卷（Listening）</button>'
     + '<button class="btn ghost" id="rstL">清除作答</button></div>';
  return h;
}
var GAP_BASE = 14; /* Listening Part 3 → l14..l19 */

/* ---- Writing ---- */
function writingView(){
  var h = '<div class="card"><h1>Writing · 45 分鐘 / 2 篇</h1>'
        + '<p class="muted">Part 1 是 email（四個提示都要寫到），Part 2 從 Article / Story 選一題。每篇約 100 字。寫完按「看範文」自我對照，這裡不自動評分。</p></div>';
  WR.forEach(function(w){
    h += '<div class="card"><div class="part"><b>'+esc(w.part)+'</b><span class="tag">'+esc(w.words)+'</span><span class="tag">'+esc(w.minutes)+'</span></div>';
    h += '<p>'+esc(w.task_en)+'</p>';
    if(w.notes){ h += '<ul>' + w.notes.map(function(n){ return '<li>'+esc(n)+'</li>'; }).join('') + '</ul>'; }
    if(w.options){ h += w.options.map(function(o){ return '<p><b>'+esc(o.k)+':</b> '+esc(o.task)+'</p>'; }).join(''); }
    h += '<p class="muted">'+esc(w.task_zh)+'</p>';
    h += '<textarea data-w="'+esc(w.part)+'" placeholder="Write your answer here…">'+esc((S.writing&&S.writing[w.part])||'')+'</textarea>';
    h += '<div class="wc" data-wc="'+esc(w.part)+'">0 words</div>';
    h += '<div class="row"><button class="btn ghost" data-wrec="'+esc(w.part)+'">記錄這篇（存進作答紀錄）</button></div>';
    h += '<details><summary>看範文（先自己寫完再看）</summary><div class="transcript">'+paras(w.sample)+'</div>';
    h += '<h3>自我檢查</h3>' + w.checklist.map(function(c){ return '<div class="chk">☐ '+esc(c)+'</div>'; }).join('');
    h += '</details></div>';
  });
  return h;
}

/* ---- 作答紀錄頁 ---- */
var ATT = null, WONLY = false;
function secName(s){ return s==='reading'?'Reading':(s==='listening'?'Listening':'Writing'); }
function fmtDate(iso){
  var d=new Date(iso);
  return (d.getMonth()+1)+'/'+d.getDate()+' '+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);
}
function historyView(){
  var log = loadLog();
  var h = '<div class="card"><h1>作答紀錄</h1>'
        + '<p class="muted">每次交卷自動存一筆，存在這台裝置的瀏覽器（最多 200 筆）。點日期可看那一次每一題你寫什麼、正解是什麼、為什麼。</p>';
  if(!log.length){
    h += '<p class="muted">還沒有紀錄。去 Reading 或 Listening 交一次卷就會出現。</p>';
  } else {
    var sum = {};
    log.forEach(function(a){ if(a.score!=null){ sum[a.sec]=sum[a.sec]||[]; sum[a.sec].push(a.score/a.total); } });
    var avg = Object.keys(sum).map(function(k){
      var arr=sum[k], m=arr.reduce(function(x,y){return x+y;},0)/arr.length;
      return '<div><b>'+secName(k)+'</b> 平均 '+Math.round(m*100)+'%</div>';
    }).join(' · ');
    if(avg) h += '<p class="muted">'+avg+'</p>';
    h += '<div class="row"><button class="btn ghost" id="expLog">匯出 JSON</button>'
       + '<button class="btn grey" id="clrLog">清除全部</button></div>';
    h += '<table style="width:100%;border-collapse:collapse;font-size:14.5px;margin-top:8px">'
       + '<tr style="text-align:left;color:#68738a;font-size:13px"><th style="padding:6px 4px">時間</th><th>項目</th><th>結果</th><th>用時</th></tr>';
    log.forEach(function(a){
      var res = a.score!=null ? a.score+'/'+a.total : (a.words+' words');
      var dur = a.dur ? Math.round(a.dur/60)+' 分' : '—';
      h += '<tr style="border-top:1px solid #e3e7f0">'
         + '<td style="padding:9px 4px"><a href="javascript:void 0" data-att="'+a.id+'" style="color:#4f46e5;font-weight:700">'+fmtDate(a.ts)+'</a></td>'
         + '<td>'+secName(a.sec)+(a.part?' · '+esc(a.part):'')+'</td>'
         + '<td><b>'+res+'</b></td><td class="muted">'+dur+'</td></tr>';
    });
    h += '</table>';
  }
  h += '</div>';
  return h;
}
function attemptView(){
  var a = ATT;
  if(!a) return '<div class="card"><p>找不到這筆紀錄。</p><button class="btn ghost" data-go="history">回列表</button></div>';
  var h = '<div class="card"><h1>'+secName(a.sec)+(a.part?' · '+esc(a.part):'')+'</h1>'
        + '<p class="muted">'+new Date(a.ts).toLocaleString('zh-TW')
        + (a.dur?' · 用時 '+Math.round(a.dur/60)+' 分':'')+'</p>';
  if(a.score!=null){
    h += '<div class="score"><div><div class="big">'+a.score+' / '+a.total+'</div><div class="muted">'+secName(a.sec)+'</div></div>'
       + '<div><b>約 '+band(a.score,a.total,a.sec)+'</b><div class="muted">換算僅供參考</div></div></div>';
  } else {
    h += '<div class="score"><div><div class="big">'+a.words+'</div><div class="muted">words</div></div>'
       + '<div><b>'+(a.words<80?'偏短（官方約 100 字）':(a.words>120?'偏長':'接近 100 字'))+'</b></div></div>';
  }
  h += '<div class="row"><button class="btn grey" data-go="history">回列表</button>'
     + '<button class="btn grey" data-del="'+a.id+'">刪除這筆</button></div></div>';

  if(a.sec==='writing'){
    h += '<div class="card"><h2>你寫的</h2><div class="transcript">'+paras(a.text||'（空白）')+'</div>';
    var w = null; WR.forEach(function(x){ if(x.part===a.part) w=x; });
    if(w){
      h += '<h3>範文</h3><div class="transcript">'+paras(w.sample)+'</div>';
      h += '<h3>自我檢查</h3>'+w.checklist.map(function(c){ return '<div class="chk">☐ '+esc(c)+'</div>'; }).join('');
    }
    h += '</div>';
    return h;
  }

  var ids = ORDER[a.sec]||[];
  var wrongN = ids.filter(function(id){ return !checkVal(id, a.answers[id]); }).length;
  h += '<div class="card"><h2>逐題檢討</h2>'
     + '<p class="muted">答對 '+(ids.length-wrongN)+' 題、答錯 '+(wrongN)+' 題（含未作答）。</p>'
     + '<div class="row"><button class="btn ghost" id="wonly">'+(WONLY?'看全部題目':'只看錯的')+'</button></div>';
  ids.forEach(function(id){
    var Q = QIDX[id]; if(!Q) return;
    var v = a.answers[id];
    var ok = checkVal(id, v);
    if(WONLY && ok) return;
    h += '<div class="q"><p class="qt"><span class="qn">'+id.slice(1)+'</span>'+esc(Q.q)+'</p>'
       + '<div class="fb '+(ok?'ok':'bad')+'">'
       + (ok ? '✔ 你的答案：'+esc(ansText(id,v))
             : '✘ 你的答案：'+esc(ansText(id,v))+'<br>正解：<span class="key">'+esc(keyText(id))+'</span>')
       + '<br>'+esc(Q.why)+'</div></div>';
  });
  h += '</div>';
  return h;
}

/* ---- 首頁 ---- */
function homeView(){
  return '<div class="card"><h1>PET 全真模擬考 · 依官方格式</h1>'
  + '<p class="muted">這份是照 Cambridge B1 Preliminary（2020 修訂版）正式卷的結構出的：題型、題數、時間都對齊，不是把題目加長而已。</p>'
  + '<table style="width:100%;border-collapse:collapse;font-size:14.5px;margin:12px 0">'
  + '<tr style="text-align:left;color:#68738a"><th style="padding:6px 4px">Paper</th><th>Parts</th><th>題數</th><th>時間</th></tr>'
  + '<tr><td style="padding:6px 4px"><b>Reading</b></td><td>6</td><td>32</td><td>45 分</td></tr>'
  + '<tr><td style="padding:6px 4px"><b>Writing</b></td><td>2</td><td>2 篇</td><td>45 分</td></tr>'
  + '<tr><td style="padding:6px 4px"><b>Listening</b></td><td>4</td><td>25</td><td>約 30 分</td></tr>'
  + '</table>'
  + '<p class="muted">建議順序：Reading（45 分）→ Writing（45 分）→ Listening（最後）。Reading 錯的題目會顯示英文解析。</p>'
  + '<button class="btn" data-go="reading">開始 Reading</button>'
  + '<button class="btn ghost" data-go="writing">Writing</button>'
  + '<button class="btn ghost" data-go="listening">Listening</button></div>'
  + '<div class="card"><h2>作答紀錄</h2><div id="scores" class="muted">尚未交卷</div>'
  + '<button class="btn ghost" data-go="history">看全部紀錄</button></div>';
}

/* ---- 交卷 / 成績 ---- */
function band(score, total, type){
  var pct = score/total;
  if(type==='reading'){
    if(score>=30) return '160+（B2 程度，Grade A/Merit 區）';
    if(score>=26) return '153–159（接近 B2，Grade B 區）';
    if(score>=23) return '140–152（B1 Pass 區）';
    if(score>=18) return '130–139（A2 程度）';
    return '130 以下（未達 B1）';
  }
  if(score>=23) return '160+（B2 程度）';
  if(score>=19) return '150–159（Grade B 區）';
  if(score>=16) return '140–149（B1 Pass 區）';
  if(score>=12) return '130–139（A2 程度）';
  return '130 以下（未達 B1）';
}
function scoreBox(sec){
  var ids = ORDER[sec], s=0;
  ids.forEach(function(id){ if(isRight(id)) s++; });
  var total = ids.length;
  return '<div class="score"><div><div class="big">'+s+' / '+total+'</div><div class="muted">'+sec+'</div></div>'
       + '<div><b>約 '+band(s,total,sec)+'</b><div class="muted">換算僅供參考，非官方成績</div></div></div>';
}
/* ---- 作答紀錄（localStorage，最多 200 筆）---- */
var LOGKEY = 'pet_exam_log_v1';
function loadLog(){ try{ var a=JSON.parse(localStorage.getItem(LOGKEY)||'[]'); return Array.isArray(a)?a:[]; }catch(e){ return []; } }
function saveLog(a){ try{ localStorage.setItem(LOGKEY, JSON.stringify(a.slice(0,200))); }catch(e){} }
function recordAttempt(sec){
  var answers = {};
  ORDER[sec].forEach(function(id){ var v=S.answers[id]; if(v!==undefined&&v!==null&&v!=='') answers[id]=v; });
  var score = 0;
  ORDER[sec].forEach(function(id){ if(checkVal(id, answers[id])) score++; });
  var st = S.startedAt && S.startedAt[sec];
  var rec = {id:Date.now(), ts:new Date().toISOString(), sec:sec, score:score, total:ORDER[sec].length,
             dur: st ? Math.round((Date.now()-st)/1000) : null, answers:answers};
  var log = loadLog(); log.unshift(rec); saveLog(log);
  S.lastAttempt = rec.id; save();
  return rec;
}
function recordWriting(part, text){
  var words = (String(text||'').trim().match(/\S+/g)||[]).length;
  var rec = {id:Date.now(), ts:new Date().toISOString(), sec:'writing', part:part, words:words, text:text,
             score:null, total:null};
  var log = loadLog(); log.unshift(rec); saveLog(log);
  S.lastAttempt = rec.id; save();
  return rec;
}

function doSubmit(sec){
  S.submitted[sec]=true; save();
  var rec = recordAttempt(sec);
  var wrong = ORDER[sec].filter(function(id){ return !isRight(id); });
  render();
  var box = document.getElementById('scoreTop');
  if(box) box.scrollIntoView({behavior:'smooth',block:'start'});
  return wrong.length;
}

/* ---- 事件 ---- */
var view='home';
function render(){
  var app=document.getElementById('app');
  if(view==='home') app.innerHTML=homeView();
  else if(view==='reading') app.innerHTML=readingView();
  else if(view==='listening') app.innerHTML=listeningView();
  else if(view==='writing') app.innerHTML=writingView();
  else if(view==='history') app.innerHTML=historyView();
  else app.innerHTML=attemptView();
  document.getElementById('tabs').innerHTML = ['home','reading','writing','listening','history'].map(function(v){
    var label={home:'首頁',reading:'Reading',writing:'Writing',listening:'Listening',history:'紀錄'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('');
  if(view==='reading'||view==='listening'){
    var sec=view;
    S.startedAt = S.startedAt || {};
    if(!S.startedAt[sec]){ S.startedAt[sec]=Date.now(); save(); }
    if(S.submitted[sec]){
      var box=document.createElement('div'); box.id='scoreTop';
      box.innerHTML = scoreBox(sec)
        + '<div class="row" style="margin:-4px 0 10px">'
        + '<button class="btn ghost" data-reveal="'+sec+'">'+(REVEAL[sec]?'隱藏答案與解析':'顯示答案與解析')+'</button>'
        + '<button class="btn ghost" data-go="history">看成績紀錄</button></div>'
        + '<p class="muted" style="margin:0 0 14px">✓ 已存進作答紀錄。答案預設不顯示，要對答案再按上面那顆。</p>';
      app.insertBefore(box, app.firstChild.nextSibling);
    }
    var btn=document.getElementById(sec==='reading'?'subR':'subL');
    if(btn) btn.onclick=function(){ doSubmit(sec); };
    var rst=document.getElementById(sec==='reading'?'rstR':'rstL');
    if(rst) rst.onclick=function(){
      ORDER[sec].forEach(function(id){ delete S.answers[id]; });
      S.submitted[sec]=false; REVEAL[sec]=false; S.startedAt[sec]=Date.now(); save(); render();
    };
  }
  if(view==='reading') startTimer();
  if(view==='writing') wireWriting();
  if(view==='history'){
    var exp=document.getElementById('expLog');
    if(exp) exp.onclick=function(){
      var blob=new Blob([JSON.stringify(loadLog(),null,2)],{type:'application/json'});
      var a2=document.createElement('a');
      a2.href=URL.createObjectURL(blob);
      a2.download='pet-attempts-'+new Date().toISOString().slice(0,10)+'.json';
      document.body.appendChild(a2); a2.click(); a2.remove();
    };
    var clr=document.getElementById('clrLog');
    if(clr) clr.onclick=function(){ if(confirm('清除全部作答紀錄？（不能復原）')){ saveLog([]); render(); } };
  }
  if(view==='attempt'){
    var wo=document.getElementById('wonly');
    if(wo) wo.onclick=function(){ WONLY=!WONLY; render(); };
  }
  var sc=document.getElementById('scores');
  if(sc){
    var log=loadLog().slice(0,3);
    sc.innerHTML = log.length ? log.map(function(a){
      return '<div style="padding:3px 0">'+fmtDate(a.ts)+' · '+secName(a.sec)+(a.part?' '+esc(a.part):'')+' · <b>'
           + (a.score!=null ? a.score+'/'+a.total : a.words+' words')+'</b></div>';
    }).join('') : '尚未交卷';
  }
}
document.addEventListener('click', function(e){
  var go=e.target.closest('[data-go]');
  if(go){ view=go.getAttribute('data-go'); if(view!=='attempt') ATT=null; WONLY=false; render(); window.scrollTo(0,0); return; }
  var rv=e.target.closest('[data-reveal]');
  if(rv){ var s2=rv.getAttribute('data-reveal'); REVEAL[s2]=!REVEAL[s2]; render(); return; }
  var at=e.target.closest('[data-att]');
  if(at){
    var aid=Number(at.getAttribute('data-att'));
    var found=loadLog().filter(function(x){ return x.id===aid; })[0];
    if(found){ ATT=found; WONLY=false; view='attempt'; render(); window.scrollTo(0,0); }
    return;
  }
  var dl=e.target.closest('[data-del]');
  if(dl){
    if(confirm('刪除這筆紀錄？')){
      var did=Number(dl.getAttribute('data-del'));
      saveLog(loadLog().filter(function(x){ return x.id!==did; }));
      ATT=null; view='history'; render(); window.scrollTo(0,0);
    }
    return;
  }
  var wr=e.target.closest('[data-wrec]');
  if(wr){
    var part=wr.getAttribute('data-wrec');
    var ta=document.querySelector('textarea[data-w="'+part+'"]');
    var rec=recordWriting(part, ta?ta.value:'');
    ATT=rec; WONLY=false; view='attempt'; render(); window.scrollTo(0,0);
    return;
  }
  var lab=e.target.closest('label.opt');
  if(lab){ S.answers[lab.getAttribute('data-q')]=Number(lab.getAttribute('data-v')); save();
    lab.parentNode.querySelectorAll('label.opt').forEach(function(l){ l.classList.remove('sel'); });
    lab.classList.add('sel'); }
});
document.addEventListener('change', function(e){
  var t=e.target;
  if(t.matches('select[data-q]')){ S.answers[t.getAttribute('data-q')]=t.value===''?undefined:Number(t.value); save(); }
  if(t.matches('input[type=text][data-q]')){ S.answers[t.getAttribute('data-q')]=t.value; save(); }
});
document.addEventListener('input', function(e){
  var t=e.target;
  if(t.matches('input[type=text][data-q]')){ S.answers[t.getAttribute('data-q')]=t.value; save(); }
  if(t.tagName==='TEXTAREA'&&t.getAttribute('data-w')){
    S.writing=S.writing||{}; S.writing[t.getAttribute('data-w')]=t.value; save();
    var n=(t.value.trim().match(/\S+/g)||[]).length;
    var wc=document.querySelector('[data-wc="'+t.getAttribute('data-w')+'"]');
    if(wc) wc.textContent=n+' words'+(n<80?' · 太短':(n>120?' · 太長':' · 剛好'));
  }
});

/* 計時 */
var timerId=null;
function startTimer(){
  if(timerId) clearInterval(timerId);
  var el=document.getElementById('rtimer'); if(!el) return;
  if(!S.startedAt) S.startedAt={};
  if(!S.startedAt.reading) S.startedAt.reading=Date.now();
  function tick(){
    var left = 45*60 - Math.floor((Date.now()-S.startedAt.reading)/1000);
    if(left<0) left=0;
    var m=Math.floor(left/60), s=left%60;
    el.textContent = (m<10?'0':'')+m+':'+(s<10?'0':'')+s;
    if(left<300) el.classList.add('warn');
    if(left<=0){ clearInterval(timerId); el.textContent='時間到'; }
  }
  tick(); timerId=setInterval(tick,1000);
}
function wireWriting(){
  document.querySelectorAll('textarea[data-w]').forEach(function(t){
    var n=(t.value.trim().match(/\S+/g)||[]).length;
    var wc=document.querySelector('[data-wc="'+t.getAttribute('data-w')+'"]');
    if(wc) wc.textContent=n+' words';
  });
}
render();
})();
</script>
</body>
</html>
"""


def build_html():
    data = {"reading": READING, "listening": LISTENING, "writing": WRITING}
    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    out = os.path.join(ROOT, "exam.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", out, len(html), "chars")


if __name__ == "__main__":
    if "--audio" in sys.argv:
        gen_audio(force="--force" in sys.argv)
    build_html()
