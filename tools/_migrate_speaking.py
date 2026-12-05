# -*- coding: utf-8 -*-
"""把 build_v2.py 的 exam.html 改成 Reading + Listening + Speaking（Writing 移出）。"""
import io
import re

P = r'C:\Users\YO\gh-pages\pet-quiz\tools\build_v2.py'
s = io.open(P, encoding='utf-8').read()

# ---------------------------------------------------------------- 1) import
s = s.replace("import bank_listening as bl            # noqa: E402",
              "import bank_listening as bl            # noqa: E402\nimport bank_speaking as bs             # noqa: E402", 1)

# ---------------------------------------------------------------- 2) bank
s = s.replace('    b["writing"] = legacy.WRITING',
              '    b["writing"] = legacy.WRITING\n    b["speaking"] = bs.SPEAKING', 1)

# ---------------------------------------------------------------- 3) drawPaper + bumpSeen
s = s.replace("""    l4:pickOne(BANK.l4,rnd,seen).id};
  return p;""",
              """    l4:pickOne(BANK.l4,rnd,seen).id,
    sp1:pickOne(BANK.speaking.p1,rnd,seen).id,
    sp2:pickOne(BANK.speaking.p2,rnd,seen).id,
    sp3:pickOne(BANK.speaking.p3,rnd,seen).id,
    sp4:pickOne(BANK.speaking.p4,rnd,seen).id};
  return p;""", 1)
s = s.replace("[p.r2,p.r3,p.r4,p.r5,p.r6,p.l3,p.l4].forEach",
              "[p.r2,p.r3,p.r4,p.r5,p.r6,p.l3,p.l4,p.sp1,p.sp2,p.sp3,p.sp4].forEach", 1)

# ---------------------------------------------------------------- 4) 狀態加入 speaking
s = s.replace("var S={seed:0,paper:null,answers:{},submitted:{reading:false,listening:false},startedAt:{},writing:{},reveal:{reading:false,listening:false}};",
              "var S={seed:0,paper:null,answers:{},submitted:{reading:false,listening:false,speaking:false},startedAt:{},writing:{},sp:{p1:{},p2:'',p3:'',p4:{}},reveal:{reading:false,listening:false}};", 1)
s = s.replace("function save(){ try{localStorage.setItem(STORE,JSON.stringify({seed:S.paper.seed,answers:S.answers,submitted:S.submitted,startedAt:S.startedAt,writing:S.writing}));",
              "function save(){ try{localStorage.setItem(STORE,JSON.stringify({seed:S.paper.seed,answers:S.answers,submitted:S.submitted,startedAt:S.startedAt,writing:S.writing,sp:S.sp}));", 1)
s = s.replace("S.paper=drawPaper(seed); S.answers={}; S.submitted={reading:false,listening:false};",
              "S.paper=drawPaper(seed); S.answers={}; S.submitted={reading:false,listening:false,speaking:false}; S.sp={p1:{},p2:'',p3:'',p4:{}};", 1)

# ---------------------------------------------------------------- 5) 換掉 writingView → speakingView
start = s.index("function writingView(){")
end = s.index("function historyView(){")
SPEAK = r'''function spSet(k){ var arr=BANK.speaking[k]; for(var i=0;i<arr.length;i++){ if(arr[i].id===S.paper[k]) return arr[i]; } return arr[0]; }
function spSvg(key){
  var sky='<rect x="0" y="0" width="400" height="170" fill="#cfe6f7"/>';
  var sun='<circle cx="345" cy="40" r="22" fill="#ffe08a"/>';
  var ground='<rect x="0" y="170" width="400" height="90" fill="#9ed3a6"/>';
  function person(x,y,c1,c2,s){ return '<circle cx="'+x+'" cy="'+(y-26)+'" r="11" fill="#f0c9a8"/>'+
    '<rect x="'+(x-10)+'" y="'+(y-15)+'" width="20" height="26" rx="7" fill="'+c1+'"/>'+
    '<rect x="'+(x-7)+'" y="'+(y+9)+'" width="5" height="16" fill="'+c2+'"/>'+
    '<rect x="'+(x+2)+'" y="'+(y+9)+'" width="5" height="16" fill="'+c2+'"/>'+
    (s?'<rect x="'+(x+10)+'" y="'+(y-12)+'" width="16" height="4" rx="2" fill="#f0c9a8"/>':''); }
  if(key==='picnic'){
    return sky+sun+ground+
      '<rect x="30" y="60" width="14" height="110" fill="#8b5e3c"/><circle cx="37" cy="55" r="34" fill="#5fae6b"/><circle cx="18" cy="72" r="20" fill="#6cbb77"/>'+
      '<polygon points="120,200 300,200 330,240 90,240" fill="#e46b6b"/>'+
      '<rect x="185" y="205" width="42" height="26" rx="4" fill="#c98d4b"/><rect x="185" y="203" width="42" height="6" rx="3" fill="#a9713a"/>'+
      person(150,196,'#4d8cff','#2c3e66')+person(255,196,'#f2a65a','#5a3d21')+person(205,192,'#8e6bd6','#3d2a5c')+
      '<circle cx="330" cy="215" r="9" fill="#f5f0e1"/><circle cx="352" cy="222" r="8" fill="#f5f0e1"/>';
  }
  if(key==='classroom'){
    return '<rect x="0" y="0" width="400" height="260" fill="#f2ece0"/>'+
      '<rect x="30" y="26" width="210" height="96" rx="4" fill="#2f5d50"/><rect x="30" y="26" width="210" height="96" rx="4" fill="none" stroke="#c9bfa4" stroke-width="4"/>'+
      '<rect x="52" y="48" width="120" height="6" fill="#e9f5ef"/><rect x="52" y="66" width="150" height="6" fill="#e9f5ef"/><rect x="52" y="84" width="90" height="6" fill="#e9f5ef"/>'+
      '<rect x="0" y="190" width="400" height="70" fill="#d8cfbd"/>'+
      '<rect x="60" y="150" width="110" height="14" rx="4" fill="#b58b5a"/><rect x="70" y="164" width="10" height="30" fill="#9a744a"/><rect x="150" y="164" width="10" height="30" fill="#9a744a"/>'+
      '<rect x="230" y="150" width="110" height="14" rx="4" fill="#b58b5a"/><rect x="240" y="164" width="10" height="30" fill="#9a744a"/><rect x="320" y="164" width="10" height="30" fill="#9a744a"/>'+
      person(100,146,'#4d8cff','#2c3e66')+person(285,146,'#e46b6b','#6b2b2b')+
      '<rect x="20" y="176" width="46" height="30" rx="3" fill="#f2a65a"/><rect x="24" y="170" width="38" height="8" rx="3" fill="#c9803a"/>';
  }
  if(key==='market'){
    return sky+sun+ground+
      '<rect x="20" y="110" width="150" height="60" fill="#f6f1e4" stroke="#c9bfa4" stroke-width="3"/>'+
      '<polygon points="14,110 176,110 164,88 26,88" fill="#e46b6b"/><rect x="40" y="88" width="26" height="22" fill="#f6f1e4"/><rect x="92" y="88" width="26" height="22" fill="#f6f1e4"/>'+
      '<rect x="236" y="120" width="150" height="52" fill="#f6f1e4" stroke="#c9bfa4" stroke-width="3"/>'+
      '<polygon points="230,120 392,120 380,98 242,98" fill="#4d8cff"/><rect x="256" y="98" width="26" height="22" fill="#f6f1e4"/><rect x="308" y="98" width="26" height="22" fill="#f6f1e4"/>'+
      '<circle cx="56" cy="140" r="9" fill="#f2a65a"/><circle cx="80" cy="142" r="8" fill="#e46b6b"/><circle cx="104" cy="140" r="9" fill="#7bbf6a"/>'+
      '<rect x="270" y="138" width="80" height="12" rx="5" fill="#c98d4b"/>'+
      person(196,196,'#8e6bd6','#3d2a5c')+person(226,200,'#f2a65a','#5a3d21');
  }
  /* football */
  return '<rect x="0" y="0" width="400" height="260" fill="#8ecf9b"/>'+
    '<rect x="0" y="120" width="400" height="4" fill="#fff"/><circle cx="200" cy="122" r="46" fill="none" stroke="#fff" stroke-width="3"/>'+
    '<rect x="18" y="70" width="34" height="104" fill="none" stroke="#fff" stroke-width="4"/>'+
    '<rect x="348" y="70" width="34" height="104" fill="none" stroke="#fff" stroke-width="4"/>'+
    person(120,150,'#4d8cff','#2c3e66')+person(170,190,'#e46b6b','#6b2b2b')+
    person(250,160,'#4d8cff','#2c3e66')+person(300,196,'#e46b6b','#6b2b2b')+
    '<circle cx="205" cy="205" r="9" fill="#fff" stroke="#333" stroke-width="2"/>';
}
function spWordNeed(k){ return k==='p1'?12:(k==='p2'?45:(k==='p3'?55:15)); }
function spScoreOf(k){
  var need=spWordNeed(k), got=0, n=0, txt='';
  if(k==='p2'||k==='p3'){ txt=S.sp[k]||''; n=1; }
  else { var qs=(k==='p1')?spSet('p1').items:spSet('p4').items;
    qs.forEach(function(it,i){ var t=S.sp[k][it.q]||''; if(t.trim()){ n++; } got+=words(t); });
    txt=qs.map(function(it){ return S.sp[k][it.q]||''; }).join(' '); n=Math.max(1,n); }
  var w=(k==='p2'||k==='p3')?words(txt):got;
  return {words:w, avg:n?w/n:0, need:need, txt:txt};
}
function spMark(){
  var parts=['p1','p2','p3','p4'], tot={gv:0,dm:0,ic:0}, detail=[], wordsAll=0;
  parts.forEach(function(k){
    var o=spScoreOf(k), t=o.txt;
    var nc=countAny(t,CONN), nb=countAny(t,B1);
    var gv=clamp(1.5+(o.avg>=o.need+8?1.5:(o.avg>=o.need?1:0))+(nb>=3?1:0.5)+(o.avg>=o.need?0.5:0));
    var dm=clamp(1+(nc>=4?2:nc>=2?1.5:0.5)+((o.avg>=o.need*1.4)?1:0)+((/\n/)?0:0));
    var ic=clamp(1+(k==='p3'||k==='p4'?(/(what about you|do you agree|shall we|i think|in my opinion|why don't we|let's)/i.test(t)?2.5:1):(/(i think|because|actually|well|for example)/i.test(t)?2.5:1))+(/\?/.test(t)?1:0)+((o.avg>=o.need)?0.5:0));
    if(!t.trim()){ gv=0; dm=0; ic=0; }
    tot.gv+=gv; tot.dm+=dm; tot.ic+=ic; wordsAll+=o.words;
    detail.push({k:k, words:o.words, need:o.need, gv:gv, dm:dm, ic:ic});
  });
  var avgOf=function(x){ return Math.round(x/4*10)/10; };
  var out={gv:Math.round(tot.gv/4), dm:Math.round(tot.dm/4), ic:Math.round(tot.ic/4)};
  out.total=out.gv+out.dm+out.ic;
  out.words=wordsAll; out.detail=detail;
  var tips=[];
  var short=detail.filter(function(d){ return d.words && d.words<d.need; });
  if(short.length) tips.push('\u6709 '+short.length+' 個 Part 的字數不足（'+short.map(function(d){return d.k.toUpperCase();}).join('、')+'）— 說得再長一點：先講「是什麼」，再加一句「為什麼」。');
  var allTxt=S.sp.p2+' '+(S.sp.p3||'');
  if(countAny(allTxt,CONN)<4) tips.push('多用連接詞：because / so / but / also / for example，聽起來才不像一句一句斷掉。');
  if(!/(what about you|do you agree|shall we|would you|do you think)/i.test(S.sp.p3||'')) tips.push('Part 3 要「互動」：講完自己的意見後加一句 What about you? / Shall we choose \u2026?');
  if(!detail.some(function(d){ return d.words>0; })) tips.push('還沒作答。');
  out.tips=tips;
  return out;
}
function spVerdict(tot){
  if(tot>=15) return ['ok','達到 B1 口說水準（文字版）'];
  if(tot>=12) return ['ok','達到 B1 邊緣 — 意思夠清楚，句子再多一點變化'];
  if(tot>=9)  return ['mid','接近 B1 — 回答太短或太像清單'];
  return ['bad','還沒達到 PET 標準 — 每題至少講 2\u20133 句'];
}
function speakingView(){
  var p=S.paper, s1=spSet('p1'), s2=spSet('p2'), s3=spSet('p3'), s4=spSet('p4');
  var h='<div class="card"><h1>Speaking</h1><p class="muted">4 parts \u00b7 約 10\u201312 分鐘 \u00b7 真考是兩人一組，這裡用「打字」練習：把你想說的話打出來，系統用 B1 標準粗估。</p></div>';

  h+='<div class="card">'+partHead('Part 1','6 questions','The examiner asks you some questions about yourself. Answer in full sentences \u2014 2\u20133 句最好。');
  s1.items.forEach(function(it,i){ var v=(S.sp.p1[it.q]||'');
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(it.q)+'</p>'+
       '<textarea class="sp" data-spk="p1" data-qk="'+esc(it.q)+'" style="min-height:84px">'+esc(v)+'</textarea>'+
       '<div class="wc">'+(words(v))+' words</div>'+
       '<details><summary>示範答案</summary><div class="transcript">'+esc(it.model)+'</div></details></div>'; });
  h+='</div>';

  h+='<div class="card">'+partHead('Part 2','1 photo','Describe the photograph for about 1 minute. 描述人物、在做什麼、在哪裡、感覺如何。')+
     '<div class="passage" style="padding:0;overflow:hidden">'+spSvg(s2.scene)+'</div>'+
     '<p class="muted">'+esc(s2.hint)+'</p>'+
     '<textarea class="sp" data-spk="p2" style="min-height:150px" placeholder="In this photo I can see \u2026">'+esc(S.sp.p2||'')+'</textarea>'+
     '<div class="wc">'+(words(S.sp.p2||''))+' words \u00b7 \u76ee\u6a19 45+</div>'+
     '<details><summary>示範答案</summary><div class="transcript">'+esc(spModelP2(s2))+'</div></details></div>';

  h+='<div class="card">'+partHead('Part 3','discussion','You and your partner talk together. 打字寫下「你會怎麼說」，記得回問對方。')+
     '<p><b>'+esc(s3.task)+'</b></p>'+
     '<div class="passage">'+s3.ideas.map(function(x){ return '<p>\u2022 '+esc(x)+'</p>'; }).join('')+'</div>'+
     '<textarea class="sp" data-spk="p3" style="min-height:150px" placeholder="I think we should \u2026 What about you?">'+esc(S.sp.p3||'')+'</textarea>'+
     '<div class="wc">'+(words(S.sp.p3||''))+' words \u00b7 \u76ee\u6a19 55+</div>'+
     '<details><summary>示範答案</summary><div class="transcript">'+esc(s3.model)+'</div></details></div>';

  h+='<div class="card">'+partHead('Part 4','4 questions','Follow-up questions about the topic. 每題 2\u20133 句，盡量給理由。');
  s4.items.forEach(function(it,i){ var v=(S.sp.p4[it.q]||'');
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(it.q)+'</p>'+
       '<textarea class="sp" data-spk="p4" data-qk="'+esc(it.q)+'" style="min-height:84px">'+esc(v)+'</textarea>'+
       '<div class="wc">'+(words(v))+' words</div>'+
       '<details><summary>示範答案</summary><div class="transcript">'+esc(it.model)+'</div></details></div>'; });
  h+='<div class="row"><button class="btn" id="subS">批改我的口說（看有沒有達到 PET）</button>'+
     '<button class="btn ghost" id="rstS">重寫</button></div></div>';
  return h;
}
function spModelP2(s2){
  if(s2.scene==='picnic') return "In this photo I can see a family having a picnic in a park. There are three people sitting on a red blanket \u2014 maybe a mum, a dad and a child. They're eating sandwiches and fruit, and there's a basket next to them. The weather is sunny and everyone looks happy. In the background there are some big trees.";
  if(s2.scene==='classroom') return "This is a classroom. I can see two students sitting at their desks and a big green board behind them. There's a teacher's desk with some books on it. The students are writing in their books, and they look quite calm. It's a bright room with a lot of light.";
  if(s2.scene==='market') return "This photo shows an outside market. There are two stalls with red and blue roofs, and they're selling fruit and vegetables. Two people are walking between the stalls. It looks busy but friendly, and the weather is nice and sunny.";
  return "In this photo some children are playing football on a green pitch. I can see four players \u2014 two in blue shirts and two in red. One of them is running after the ball. There's a goal at the side of the pitch, and it looks like a school match.";
}
function spSubmit(){
  S.submitted.speaking=true; save();
  var m=spMark();
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:'speaking',part:'Speaking \u00b7 4 parts',
    score:m.total,total:15,words:m.words,marks:m,sp:JSON.parse(JSON.stringify(S.sp)),seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  pingDone('speaking',m.total,15,m.words+' \u5b57');
  render();
  window.scrollTo(0,0);
}
function spScoreBox(){
  var m=spMark()||{}, v=spVerdict(m.total||0);
  var h='<div class="card"><h2>\u53e3\u8aaa\u6210\u7e3e\uff08\u6587\u5b57\u7248\u79df\u4f30\uff09</h2><div class="score">'+
    '<div><div class="big">'+(m.total||0)+' / 15</div><div class="muted">Grammar & Vocabulary '+m.gv+' \u00b7 Discourse '+m.dm+' \u00b7 Interactive '+m.ic+'</div></div>'+
    '<div><b>'+esc(v[1])+'</b><div class="muted">發音無法用打字判斷，練習時請大聲唸出來</div></div></div>';
  if(m.detail) h+='<table><tr><th>Part</th><th>\u5b57\u6578 / \u5efa\u8b70</th><th>G&V</th><th>Disc.</th><th>Inter.</th></tr>'+
    m.detail.map(function(d){ return '<tr><td><b>'+d.k.toUpperCase()+'</b></td><td>'+d.words+' / '+d.need+'</td><td>'+d.gv+'</td><td>'+d.dm+'</td><td>'+d.ic+'</td></tr>'; }).join('')+'</table>';
  if(m.tips&&m.tips.length) h+='<ul class="tips">'+m.tips.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
  h+='<div class="row" style="margin-top:10px"><button class="btn ghost" id="newAfter">換一份新題</button>'+
     '<button class="btn ghost" data-go="history">看紀錄</button></div></div>';
  return h;
}
var CONN=['because','so','but','and','also','however','although','when','if','while','then','after that','finally','for example','in my opinion'];
var B1=['because','although','if','when','which','who','that','will','would','have been','going to','was','were','could','more than'];
function countAny(t,arr){ var s=String(t||'').toLowerCase(),n=0; arr.forEach(function(k){ if(s.indexOf(k)>=0) n++; }); return n; }
function clamp(v){ v=Math.round(v); if(v<0) v=0; if(v>5) v=5; return v; }

'''
s = s[:start] + SPEAK + s[end:]

# ---------------------------------------------------------------- 6) nav / home
s = s.replace("""  document.getElementById('tabs').innerHTML=['home','reading','writing','listening','history'].map(function(v){
    var label={home:'\\u9996\\u9801',reading:'Reading',writing:'Writing',listening:'Listening',history:'\\u7d00\\u9304'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('');""",
"""  document.getElementById('tabs').innerHTML=['home','reading','listening','speaking','history'].map(function(v){
    var label={home:'\\u9996\\u9801',reading:'Reading',listening:'Listening',speaking:'Speaking',history:'\\u7d00\\u9304'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('')+'<a href="writing.html" style="flex:0 0 auto;background:transparent;border:1px dashed var(--line);color:#9fc0ff;border-radius:999px;padding:6px 13px;font-size:14px;text-decoration:none">Writing</a>';""", 1)

s = s.replace("""        '<div class="row"><button class="btn" data-go="reading">\\u958b\\u59cb Reading</button>'+
        '<button class="btn ghost" data-go="writing">Writing</button>'+
        '<button class="btn ghost" data-go="listening">Listening</button></div>'+""",
"""        '<div class="row"><button class="btn" data-go="reading">\\u958b\\u59cb Reading</button>'+
        '<button class="btn ghost" data-go="listening">Listening</button>'+
        '<button class="btn ghost" data-go="speaking">Speaking</button></div>'+
        '<div class="row"><a class="btn ghost" href="writing.html" style="text-decoration:none">Writing\\uff08\\u5beb\\u4f5c\\uff0c\\u53e6\\u4e00\\u9801\\uff09</a></div>'+""", 1)

# Writing 在首頁表格移出 → 改成註解說明
s = s.replace("""        '<tr><td>Writing</td><td>2</td><td>2 \\u7bc7</td><td>45 min</td></tr>'+
        '<tr><td>Listening</td><td>4</td><td>25</td><td>~30 min</td></tr></table>'+""",
"""        '<tr><td>Listening</td><td>4</td><td>25</td><td>~30 min</td></tr>'+
        '<tr><td>Speaking</td><td>4</td><td>\\u6253\\u5b57\\u7df4\\u7fd2</td><td>~10 min</td></tr></table>'+
        '<p class="muted">Writing \\u5df2\\u79fb\\u5230\\u53e6\\u4e00\\u9801\\uff1a<a href="writing.html" style="color:#9fc0ff">writing.html</a></p>'+""", 1)

# ---------------------------------------------------------------- 7) render + secName + history
s = s.replace("""  else if(view==='listening') app.innerHTML=listeningView();
  else if(view==='writing') app.innerHTML=writingView();""",
"""  else if(view==='listening') app.innerHTML=listeningView();
  else if(view==='speaking') app.innerHTML=speakingView();""", 1)

s = s.replace("function secName(s){ return s==='reading'?'Reading':s==='listening'?'Listening':'Writing'; }",
              "function secName(s){ return s==='reading'?'Reading':s==='listening'?'Listening':s==='speaking'?'Speaking':s==='writing'?'Writing':s; }", 1)

# history 顯示：speaking 用 /15
s = s.replace("      var res=a.score!=null? a.score+'/'+a.total : (a.words+' words');",
              "      var res=a.score!=null? a.score+'/'+a.total : (a.words+' words');\n      if(a.sec==='speaking') res='\\u53e3\\u8aaa '+(a.marks?a.marks.total:0)+'/15';", 1)

# speaking 專用 render 區塊（插在 if(view==='reading') startTimer(); 之前）
s = s.replace("  if(view==='reading') startTimer();",
"""  if(view==='speaking'){
    document.querySelectorAll('textarea.sp').forEach(function(ta){
      var k=ta.getAttribute('data-spk'), qk=ta.getAttribute('data-qk');
      function store(){
        if(k==='p2'||k==='p3') S.sp[k]=ta.value;
        else { if(!S.sp[k]) S.sp[k]={}; S.sp[k][qk]=ta.value; }
        save();
        var wc=ta.parentNode.querySelector('.wc'); if(wc){ var n=words(ta.value); wc.textContent=n+' words'+(n<spWordNeed(k)?' \\u00b7 \\u592a\\u77ed':' \\u00b7 \\u2713'); }
      }
      ta.addEventListener('input',store);
    });
    var sb=document.getElementById('subS'); if(sb) sb.onclick=spSubmit;
    var rs=document.getElementById('rstS'); if(rs) rs.onclick=function(){
      S.sp={p1:{},p2:'',p3:'',p4:{}}; S.submitted.speaking=false; save(); render(); };
    if(S.submitted.speaking){
      var box=document.createElement('div'); box.id='scoreTop'; box.innerHTML=spScoreBox();
      app.insertBefore(box, app.firstChild.nextSibling);
      var na=document.getElementById('newAfter');
      if(na) na.onclick=function(){ newPaper(); view='home'; render(); window.scrollTo(0,0); };
    }
  }
  if(view==='reading') startTimer();""", 1)

# attemptView：speaking 專用
s = s.replace("""  if(a.sec==='writing'){""",
"""  if(a.sec==='speaking'){
    var mm=a.marks||{};
    h+='<div class="card"><h2>\\u53e3\\u8aaa\\u5167\\u5bb9</h2>';
    ['p1','p2','p3','p4'].forEach(function(k){
      var v=(a.sp&&a.sp[k])||'';
      if(typeof v==='string'){ if(v.trim()) h+='<h3>'+k.toUpperCase()+'</h3><div class="transcript">'+paras(v)+'</div>'; }
      else { var ks=Object.keys(v); if(ks.length){ h+='<h3>'+k.toUpperCase()+'</h3>'+ks.map(function(q){ return '<p class="muted">'+esc(q)+'</p><div class="transcript">'+paras(v[q])+'</div>'; }).join(''); } }
    });
    if(mm.tips&&mm.tips.length) h+='<h3>\\u5efa\\u8b70</h3><ul class="tips">'+mm.tips.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
    return h+'</div>';
  }
  if(a.sec==='writing'){""", 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('patched build_v2.py')
