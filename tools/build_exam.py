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
  if(!S.submitted.reading && !S.submitted.listening) return '';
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
    h += '<details><summary>看範文（先自己寫完再看）</summary><div class="transcript">'+paras(w.sample)+'</div>';
    h += '<h3>自我檢查</h3>' + w.checklist.map(function(c){ return '<div class="chk">☐ '+esc(c)+'</div>'; }).join('');
    h += '</details></div>';
  });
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
  + '<div class="card"><h2>你的成績</h2><div id="scores" class="muted">尚未交卷</div></div>';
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
function doSubmit(sec){
  S.submitted[sec]=true; save();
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
  else app.innerHTML=writingView();
  document.getElementById('tabs').innerHTML = ['home','reading','writing','listening'].map(function(v){
    var label={home:'首頁',reading:'Reading',writing:'Writing',listening:'Listening'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('');
  if(view==='reading'||view==='listening'){
    var sec=view, box=document.createElement('div');
    if(S.submitted[sec]){
      box.id='scoreTop'; box.innerHTML=scoreBox(sec);
      app.insertBefore(box, app.firstChild.nextSibling);
    }
    var btn=document.getElementById(sec==='reading'?'subR':'subL');
    if(btn) btn.onclick=function(){ doSubmit(sec); };
    var rst=document.getElementById(sec==='reading'?'rstR':'rstL');
    if(rst) rst.onclick=function(){
      ORDER[sec].forEach(function(id){ delete S.answers[id]; });
      S.submitted[sec]=false; save(); render();
    };
  }
  if(view==='reading') startTimer();
  if(view==='writing') wireWriting();
  var sc=document.getElementById('scores');
  if(sc){
    var parts=[];
    ['reading','listening'].forEach(function(k){
      if(S.submitted[k]){ var s=0; ORDER[k].forEach(function(id){ if(isRight(id)) s++; });
        parts.push('<div><b>'+k+'</b> '+s+'/'+ORDER[k].length+'</div>'); }
    });
    sc.innerHTML = parts.length? parts.join('') : '尚未交卷';
  }
}
document.addEventListener('click', function(e){
  var go=e.target.closest('[data-go]');
  if(go){ view=go.getAttribute('data-go'); render(); window.scrollTo(0,0); return; }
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
  var key='rt0'; var left = 45*60 - Math.floor((Date.now()-(S.rt0||(S.rt0=Date.now())))/1000);
  if(!S.rt0){ S.rt0=Date.now(); save(); }
  function tick(){
    left = 45*60 - Math.floor((Date.now()-S.rt0)/1000);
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
