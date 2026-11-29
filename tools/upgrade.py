# -*- coding: utf-8 -*-
"""PET 題庫升級：聽力加長(13題)、閱讀 Part3/Part5 加難、檢討文字更新。"""
import io, re, json

P = 'index.html'
s = io.open(P, encoding='utf-8').read()

# ---------- 1. 換掉 Part 5 cloze ----------
new_cloze_passage = (
    "Dear Mr Hill,\n"
    "I am writing to apply (1) ___ the summer job advertised on your website. I am seventeen and I will "
    "(2) ___ starting college in September, so I am free until then.\n"
    "I am particularly interested (3) ___ working outdoors, and I have experience of looking (4) ___ young "
    "children: last summer I helped at a holiday club for six weeks.\n"
    "I am available to start (5) ___ 1 July, and I would be grateful if you could tell me whether (6) ___ not "
    "training is provided.\n"
    "Yours sincerely,\nMia Chen"
)
start = s.index('passage:"Hi Ben,')
end = s.index('",', start)
s = s[:start] + 'passage:' + json.dumps(new_cloze_passage, ensure_ascii=False) + ',' + s[end + 2:]

# ---------- 2. 換掉 Part 5 六個空格 ----------
old_items_start = s.index('{q:"(1)：Thanks ___ your email."')
old_items_end = s.index(']}\n  ];', old_items_start)
new_items = (
    '{q:"(1)：I am writing to apply ___ the summer job.", accept:["for"], t:"apply for a job＝應徵工作。"},\n'
    '        {q:"(2)：I will ___ starting college in September.", accept:["be"], t:"will be + V-ing＝未來進行式，表達已安排的計畫。"},\n'
    '        {q:"(3)：I am particularly interested ___ working outdoors.", accept:["in"], t:"be interested in + V-ing。"},\n'
    '        {q:"(4)：I have experience of looking ___ young children.", accept:["after"], t:"look after＝照顧。"},\n'
    '        {q:"(5)：I am available to start ___ 1 July.", accept:["on"], t:"有明確日期的那一天用 on。"},\n'
    '        {q:"(6)：tell me whether ___ not training is provided.", accept:["or"], t:"whether or not＝是否，固定搭配。"}\n      '
)
s = s[:old_items_start] + new_items + s[old_items_end:]

# ---------- 3. 重建 EXPO / EXPO_EN 的聽力與 r2/r4 條目 ----------
NEW_ZH = {
 'l0_0': '關鍵句：They\'ve moved it to half past five。3.00 是原本的時間（第一個聽到的數字就是陷阱），7.00 是她跟姊姊約的時間。',
 'l0_1': '關鍵句：Outside the north gate. The west gate is closed for building work。west gate 施工關閉，是典型「聽到關鍵字就選」的陷阱。',
 'l1_0': '關鍵句：the zip has already broken。尺寸與顏色都不是問題；後面提到 in stock 會讓人誤以為是尺寸問題，那是換貨的限制不是毛病。',
 'l1_1': '關鍵句：may I suggest the blue pair。退款要三個工作天，趕不上星期四的旅行，所以「退錢」不是她要的答案。',
 'l2_0': '關鍵句：you still need two photos and your student card。免費不等於不用帶東西；form takes five minutes 是流程說明，不是要他自己帶表格。',
 'l2_1': '關鍵句：Six today, not eight, because there\'s a concert in the hall。音樂會是提早閉館的原因，不是六點開始——把因果接錯就會選 B。',
 'l3_0': '關鍵句：If he can already steer a boat, the improvers\' course is the better one。首日的小測驗是課程的一部分，不是另一種課，這是 A/C 的陷阱。',
 'l3_1': '關鍵句：We\'ve got a wetsuit at home, so we\'ll bring it。午餐已含在學費；new trainers 是對方叫她「不要」帶的。',
 'l3_2': '關鍵句：the form must be signed by a parent. We need it by the thirtieth of June。付款和照片都沒提到期限。',
 'l3_3': '關鍵句：Nine o\'clock, but on the first day please arrive at half past eight。九點是正式開始，八點半是報到。',
 'l4_0': '關鍵句：cloakroom is closed for repairs，所以大型行李放門口的 free lockers。cloakroom 是最直覺的錯答案。',
 'l4_1': '兩件事都改了：moved from room three to the lecture theatre，而且現在 two fifteen instead of two o\'clock。只選「換房間」就漏一半。',
 'l4_2': '關鍵句：change at Oxford and take the bus from stand C, not stand A, as the notice on platform two says。廣播明確更正月台上的告示。',
 'r2_0': '第一段：customers would drive to the out-of-town shopping centre instead，商家怕客人被吸走。文中沒說「沒被諮詢」，那是常識推測不是文本證據。',
 'r2_1': '"I was sure it would ruin us. In fact…" — In fact 後面就是態度反轉。態度題要抓轉折詞（but / in fact / however），答案幾乎都在後面。',
 'r2_2': 'takings 指營業額。前一句說客人會跑去別的地方，後一句說 takings fall by a fifth，用上下文推「收入」。不是關店數、也不是客訴。',
 'r2_3': '免費巴士 stops running at six in the evening，所以晚下班的人還是開車。B 錯：十點前可送貨，不是全面禁止。C 錯：三分之一遊客來自其他城鎮。',
 'r2_4': '研究者的結論：the lesson is not that cars are always the problem… give people a reason to stay。光禁止車輛不夠，要有讓人停留的設施。',
 'r4_0': 'apply for a job＝應徵。apply to 接「機構」，apply for 接「職位／東西」。',
 'r4_1': 'will be starting＝未來進行式，表示已經安排好的計畫。will start 也可以，但空格前已有 will，所以只能填 be。',
 'r4_2': 'be interested in + N/V-ing。interested 後面一定接 in，不能接 on 或 for。',
 'r4_3': 'look after＝照顧。look for 是尋找、look at 是看，意思完全不同。',
 'r4_4': '有明確日期（1 July）的那一天用 on；只有月份用 in（in July），只有時間點用 at。',
 'r4_5': 'whether or not＝是否，固定搭配。if or not 是錯的寫法，這也是常見考點。',
}
NEW_EN = {
 'l0_0': "Key line: 'They've moved it to half past five.' 3.00 is the original time — the first number you hear is usually the trap — and 7.00 is when she meets her sister.",
 'l0_1': "Key line: 'Outside the north gate. The west gate is closed for building work.' The west gate is the obvious distractor for anyone who grabs the first gate they hear.",
 'l1_0': "Key line: 'the zip has already broken.' Size and colour are fine; the later mention of 'in stock' is about exchanging, not about the fault.",
 'l1_1': "Key line: 'may I suggest the blue pair?' A refund takes three working days, which is too late for Thursday's trip, so money back is not the answer.",
 'l2_0': "Key line: 'you still need two photos and your student card.' Free does not mean you need nothing; the five-minute form is a process detail, not something he must bring.",
 'l2_1': "Key line: 'Six today, not eight, because there's a concert in the hall.' The concert is the reason for closing early — it does not start at six.",
 'l3_0': "Key line: 'If he can already steer a boat, the improvers' course is the better one.' The short test on day one is part of the course, not a separate course.",
 'l3_1': "Key line: 'We've got a wetsuit at home, so we'll bring it.' Lunch is included, and new trainers are exactly what she tells him NOT to bring.",
 'l3_2': "Key line: 'the form must be signed by a parent. We need it by the thirtieth of June.' No deadline is given for payment or photos.",
 'l3_3': "Key line: 'Nine o'clock, but on the first day please arrive at half past eight.' Nine is the start; 8.30 is registration.",
 'l4_0': "Key line: the cloakroom is closed for repairs, so large bags go in the free lockers by the entrance. 'Cloakroom' is the intuitive wrong answer.",
 'l4_1': "Both details change: 'moved from room three to the lecture theatre' and 'now begins at two fifteen instead of two o'clock'. Choosing only the room is half the answer.",
 'l4_2': "Key line: 'change at Oxford and take the bus from stand C, not stand A, as the notice on platform two says.' The announcement explicitly corrects the platform sign.",
 'r2_0': "Paragraph one: 'customers would drive to the out-of-town shopping centre instead' — the shopkeepers feared losing trade. Not being consulted is never stated, so it is guesswork, not evidence.",
 'r2_1': "'I was sure it would ruin us. In fact…' The attitude flips right after 'In fact'. For attitude questions, follow the linkers — but, however, in fact — the answer usually sits after them.",
 'r2_2': "'Takings' means the money a shop receives. The sentence before says customers would go elsewhere, and the next says takings fell by a fifth — use context, not the dictionary.",
 'r2_3': "The free bus 'stops running at six in the evening', so people who work late still drive. B is wrong: deliveries are allowed before ten, not banned. C is wrong: a third of visitors come from other towns.",
 'r2_4': "The researchers' conclusion: 'the lesson is not that cars are always the problem… give people a reason to stay.' Removing traffic alone is not enough.",
 'r4_0': "'Apply for' a job or a course; 'apply to' takes an institution. Very common PET trap.",
 'r4_1': "'Will be starting' is the future continuous for an arranged plan. 'Will start' also works, but 'will' is already there, so only 'be' fits.",
 'r4_2': "'Be interested in' + noun or -ing. Never 'interested on' or 'interested for'.",
 'r4_3': "'Look after' = take care of. 'Look for' = search, 'look at' = watch — completely different meanings.",
 'r4_4': "Use 'on' with a specific date (on 1 July), 'in' with a month, 'at' with a clock time.",
 'r4_5': "'Whether or not' is a fixed phrase. 'If or not' is incorrect — a classic exam trap.",
}


def rebuild(s, map_name, new_entries):
    i = s.index('var ' + map_name + ' = {')
    j = s.index('\n  };', i)
    body = s[i:j]
    lines = body.split('\n')
    head = lines[0]
    drop = set(new_entries)
    kept = [head]
    for ln in lines[1:]:
        key = ln.strip().split(':')[0]
        if key in drop:
            continue
        kept.append(ln)
    added = ['    %s:%s,' % (k, json.dumps(v, ensure_ascii=False)) for k, v in new_entries.items()]
    out = kept + added
    txt = '\n'.join(out).rstrip().rstrip(',')
    return s[:i] + txt + s[j:]


s = rebuild(s, 'EXPO', NEW_ZH)
s = rebuild(s, 'EXPO_EN', NEW_EN)

# ---------- 4. 聽力總題數 9 → 13、首頁文案 ----------
s = s.replace('if (test === "listening") return 9;', 'if (test === "listening") return 13;')
s = s.replace('"9 questions\u3000\u00b7\u3000Parts 1\u20133, replayable"', '"13 questions\u3000\u00b7\u3000Parts 1\u20133, replayable"')

io.open(P, 'w', encoding='utf-8').write(s)
print('ok, file chars:', len(s))
