# -*- coding: utf-8 -*-
import io, sys

p = 'build_v2.py'
s = io.open(p, encoding='utf-8').read()

# 1) 說明文字：每段自動播兩次
old_note = "4 parts \\u00b7 25 questions \\u00b7 about 30 minutes \\u00b7 \\u6bcf\\u6bb5\\u53ef\\u91cd\\u807d"
new_note = "4 parts \\u00b7 25 questions \\u00b7 about 30 minutes \\u00b7 \\u6bcf\\u6bb5\\u81ea\\u52d5\\u64ad\\u5169\\u6b21\\uff08\\u6b63\\u5f0f\\u8003\\u4e5f\\u662f\\uff09"
print('note count', s.count(old_note))
s = s.replace(old_note, new_note)

# 2) 每段音檔播完自動再播一次（模擬正式考）
hook = u"""/* \u6b63\u5f0f\u8003\uff1a\u6bcf\u6bb5\u8072\u5e36\u807d\u5169\u6b21 */
document.addEventListener('ended',function(e){
  var a=e.target;
  if(!a||a.tagName!=='AUDIO') return;
  var n=parseInt(a.getAttribute('data-play')||'0',10);
  if(n>=1) return;
  a.setAttribute('data-play','1');
  var tip=document.createElement('div');
  tip.className='muted';
  tip.textContent='\u7b2c 1 \u6b21\u64ad\u5b8c \u2014 4 \u79d2\u5f8c\u518d\u64ad\u4e00\u6b21\uff08\u6b63\u5f0f\u8003\u6bcf\u6bb5\u90fd\u807d\u5169\u6b21\uff09';
  if(a.parentNode) a.parentNode.insertBefore(tip,a.nextSibling);
  setTimeout(function(){ if(tip.parentNode) tip.remove(); },4600);
  setTimeout(function(){ try{ a.currentTime=0; a.play(); }catch(err){} },4000);
},true);

render();"""

if 'data-play' not in s:
    assert s.count(u"\nrender();\n</script>") == 1, s.count(u"\nrender();\n</script>")
    s = s.replace(u"\nrender();\n</script>", u"\n" + hook + u"\n</script>")
    print('hook inserted')
else:
    print('hook already there')

io.open(p, 'w', encoding='utf-8').write(s)
print('JS_HOOK_OK')
