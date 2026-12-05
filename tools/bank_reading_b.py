# -*- coding: utf-8 -*-
"""PET 閱讀 Part 5（選擇式填空）與 Part 6（開放式填空）題庫。"""

# ---------------- Reading Part 5：字彙選擇填空（整套抽，6 題） ----------------
R5_SETS = [
    {
        "id": "r5x02",
        "title": "Walking to school",
        "lead_en": "Read the text and choose the best word for each gap.",
        "lead_zh": "閱讀下面文章，選出最適合每個空格的字（4 選 1，共 6 題）。",
        "passage": """Thirty years ago, most children in Britain walked to school. Today fewer than half do, and the (1) ___ are easy to guess: parents work further away, roads feel busier, and the school is often too far to walk.

Some towns are trying to (2) ___ the habit back. In one experiment, five roads near a primary school were closed to cars for an hour each morning. The council expected complaints. (3) ___ , most parents said the streets felt safer, and the number of children walking rose by a third in six months.

The scheme is not free. It (4) ___ two staff to open and close the barriers, and some drivers simply ignore the signs. But the head teacher argues that the (5) ___ on health is worth the cost: children who walk arrive more awake and are (6) ___ to concentrate in the first lesson.""",
        "items": [
            {"q": "(1)", "o": ["causes", "results", "reasons", "purposes"], "a": 2,
             "why": "後面接「父母工作地點更遠、路更忙」都是原因 → reasons。causes 也可以但 reasons 是最自然搭配（the reasons are easy to guess）。"},
            {"q": "(2)", "o": ["bring", "take", "carry", "put"], "a": 0,
             "why": "bring back a habit = 把習慣找回來。take back 是「收回」，carry back 不搭。"},
            {"q": "(3)", "o": ["However", "Therefore", "Instead", "Besides"], "a": 2,
             "why": "前面期待抱怨、後面卻說多數家長覺得更安全 → 對比而且語氣是「結果相反」→ Instead（結果反而）。However 只表轉折，這裡強調「反而」。"},
            {"q": "(4)", "o": ["takes", "spends", "costs", "uses"], "a": 0,
             "why": "It takes + 人 + 時間/人力 = 需要（兩名人力）。spend 主詞要是人；cost 主詞是事物但接錢。這裡是人力 → takes。"},
            {"q": "(5)", "o": ["effect", "change", "difference", "condition"], "a": 0,
             "why": "the effect on health = 對健康的影響。difference 要說 make a difference to；condition 是狀況。"},
            {"q": "(6)", "o": ["able", "possible", "probable", "capable"], "a": 0,
             "why": "be able to concentrate = 能夠專心。possible 不能以人作主詞；capable 要接 of。"},
        ],
    },
    {
        "id": "r5x03",
        "title": "The book club that nobody joined",
        "lead_en": "Read the text and choose the best word for each gap.",
        "lead_zh": "閱讀下面文章，選出最適合每個空格的字（4 選 1，共 6 題）。",
        "passage": """When Hana started a book club at her local library, she expected ten or twelve people. Three came to the first meeting, and one of them was her neighbour, who had (1) ___ promised to come.

She decided to give it six months. Instead of advertising more, she changed the (2) ___ : short books only, nothing over 200 pages, and no classics. The (3) ___ was immediate \u2014 eight people at the next meeting, and eleven the month after.

Hana thinks the problem had been the books themselves. 'People want to read, but they are (4) ___ of committing to 500 pages they might hate,' she says. 'A short book is a small risk.'

The club now has a waiting list. Hana has been (5) ___ to start a second group on Saturdays, but she is not sure. 'The reason it works is that everybody talks,' she says. 'If it gets too big, the quiet ones stop speaking, and then it is just me (6) ___ a lecture.'""",
        "items": [
            {"q": "(1)", "o": ["only", "just", "still", "yet"], "a": 0,
             "why": "one of them was her neighbour, who had only promised to come = 只是因為答應過才來（暗示不情願）。just 也可，但 only 與『三個人裡有一個是…』的語氣最合。"},
            {"q": "(2)", "o": ["rules", "plans", "orders", "laws"], "a": 0,
             "why": "後面列的是規則（只看短書、不看經典）→ the rules。plans 是計畫內容，orders/laws 語氣不對。"},
            {"q": "(3)", "o": ["answer", "effect", "end", "reason"], "a": 1,
             "why": "the effect was immediate = 效果立刻出現（人數從 3 變 8、11）。answer 是回答問題用。"},
            {"q": "(4)", "o": ["afraid", "worried", "nervous", "frightened"], "a": 0,
             "why": "be afraid of + V-ing = 害怕做某事。afraid of committing 最自然；worried about 要換介系詞。"},
            {"q": "(5)", "o": ["asked", "told", "said", "spoken"], "a": 0,
             "why": "has been asked to start = 被請求開第二團。tell/say 不用這種被動句型；spoken to 要加 to。"},
            {"q": "(6)", "o": ["giving", "making", "doing", "taking"], "a": 0,
             "why": "give a lecture = 講課（固定搭配）。make/do/take 都不與 lecture 這樣搭配。"},
        ],
    },
]

# ---------------- Reading Part 6：開放式填空（整套抽，6 題） ----------------
R6_SETS = [
    {
        "id": "r6x02",
        "title": "Email about a school trip",
        "lead_en": "Read the email and write ONE word for each gap.",
        "lead_zh": "閱讀這封 email，每個空格填入一個字（共 6 題，只寫一個字）。",
        "passage": """Hi Sam,

Thanks for your message \u2014 it was great to hear (1) ___ you. I am sorry I did not reply earlier, but we have been busy (2) ___ the school trip.

We went to the science museum on Thursday. It was much better (3) ___ I expected. There was an exhibition about space, and we were allowed to try the equipment, (4) ___ was the best part.

The only problem was the journey. The coach broke (5) ___ about twenty miles from the museum, so we arrived an hour late. Luckily the driver had a phone, (6) ___ he called the garage and someone came quite quickly.

Write soon and tell me about your holiday.

Tom""",
        "items": [
            {"q": "(1)", "accept": ["from"], "why": "hear from somebody = 收到某人的消息。"},
            {"q": "(2)", "accept": ["with"], "why": "be busy with something = 忙於某事。"},
            {"q": "(3)", "accept": ["than"], "why": "much better than = 比…好得多（比較級用 than）。"},
            {"q": "(4)", "accept": ["which"], "why": "逗號後的非限定關係代名詞，指前面整件事 → which。"},
            {"q": "(5)", "accept": ["down"], "why": "break down = 拋錨（車子故障）。"},
            {"q": "(6)", "accept": ["so"], "why": "前面有手機 → 所以打電話叫修車廠，因果關係用 so。"},
        ],
    },
    {
        "id": "r6x03",
        "title": "Article about a park run",
        "lead_en": "Read the article and write ONE word for each gap.",
        "lead_zh": "閱讀這篇文章，每個空格填入一個字（共 6 題，只寫一個字）。",
        "passage": """Every Saturday morning at nine o'clock, about three hundred people meet in the park and run five kilometres. Nobody wins, nobody pays, and (1) ___ is no medal at the end.

The idea started in 2004 (2) ___ a small group of friends in London. They wanted to run regularly but found that organised races were expensive and (3) ___ competitive. Their answer was simple: a free weekly run that anybody could join, including people (4) ___ had never run before.

Today there are more than two thousand park runs around the world. The rules have not changed much. You run at your own speed, you can walk (5) ___ you want to, and you only need to register once.

Organisers say the success is not really about running. 'People come for the exercise,' says one volunteer, 'but they stay (6) ___ of the people they meet. It is a social club that happens to move.'""",
        "items": [
            {"q": "(1)", "accept": ["there"], "why": "there is no medal = 沒有獎牌（there is 句型）。"},
            {"q": "(2)", "accept": ["with"], "why": "start with a group of friends = 由一小群朋友開始。"},
            {"q": "(3)", "accept": ["too"], "why": "expensive and too competitive = 太競爭（too + 形容詞，負面）。"},
            {"q": "(4)", "accept": ["who", "that"], "why": "關係代名詞指人 → who（口語也可 that）。"},
            {"q": "(5)", "accept": ["if", "when"], "why": "you can walk if you want to = 想走就走（條件）。when 也可但 if 最自然。"},
            {"q": "(6)", "accept": ["because"], "why": "they stay because of the people = 因為人才留下來（because of + 名詞）。"},
        ],
    },
    {
        "id": "r6x04",
        "title": "Notice about a swimming class",
        "lead_en": "Read the notice and write ONE word for each gap.",
        "lead_zh": "閱讀這則公告，每個空格填入一個字（共 6 題，只寫一個字）。",
        "passage": """ADULT SWIMMING CLASSES

Classes are held on Tuesday evenings (1) ___ 7 and 8 o'clock. They are suitable for adults (2) ___ can swim a little but want to improve their technique.

The course lasts ten weeks and (3) ___ £60 in total, which works out (4) ___ £6 a lesson. Payment is due before the first class.

You will need to bring your own towel and goggles. We recommend arriving ten minutes early, (5) ___ you will need time to change.

Places are limited to twelve, so please book early. If you have (6) ___ questions, ask at the reception desk.""",
        "items": [
            {"q": "(1)", "accept": ["between"], "why": "between 7 and 8 o'clock = 七點到八點之間。"},
            {"q": "(2)", "accept": ["who", "that"], "why": "關係代名詞指 adults → who。"},
            {"q": "(3)", "accept": ["costs"], "why": "The course costs £60 = 課程費用 £60（主詞是課程）。"},
            {"q": "(4)", "accept": ["at"], "why": "work out at = 平均算下來是（金額）。"},
            {"q": "(5)", "accept": ["because", "as", "since"], "why": "後面解釋原因（需要時間換衣服）→ because。"},
            {"q": "(6)", "accept": ["any"], "why": "if you have any questions = 如果有任何問題。"},
        ],
    },
]
