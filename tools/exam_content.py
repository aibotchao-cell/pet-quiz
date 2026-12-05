# -*- coding: utf-8 -*-
"""B1 Preliminary (PET) 全真模擬考內容 — 依官方 2020 修訂版格式。

Reading : 6 parts / 32 題 / 45 分鐘
Listening: 4 parts / 25 題
Writing : 2 parts / 45 分鐘
"""

READING = [
    {
        "part": "Part 1",
        "type": "mc",
        "minutes": "5 questions",
        "lead_en": "For each question, choose the correct answer.",
        "lead_zh": "看五則簡短告示／訊息，各選一個正確答案。",
        "items": [
            {
                "text": "LIBRARY NOTICE\nThe book return box is out of order until Friday. Please return books to the desk on the ground floor. No fines will be charged this week.",
                "q": "What does the notice tell people to do?",
                "o": ["Use a different place to return books",
                      "Pay their fines before Friday",
                      "Come back when the library reopens"],
                "a": 0,
                "why": "The box is broken, so books go to the desk on the ground floor. B is wrong: no fines this week. C is wrong: only the box is out of order, not the library."
            },
            {
                "text": "Hi Dan — the meeting has overrun, so I can't get the 6.15 train. I'll take the 7.40 and come straight to the restaurant, so don't wait for me at the station. Priya",
                "q": "Why is Priya writing to Dan?",
                "o": ["To explain that she will arrive late",
                      "To ask him to meet her at the station",
                      "To say she cannot come this evening"],
                "a": 0,
                "why": "She takes a later train but still comes to the restaurant. 'Don't wait for me at the station' rules out B; she is still coming, so C is wrong."
            },
            {
                "text": "SHOP ASSISTANT WANTED\nSaturdays, 9–5. You must be over 16. Ask for a form in the shop — we cannot take applications by phone or email.",
                "q": "How should people apply for the job?",
                "o": ["By phoning the shop", "By going to the shop", "By sending an email"],
                "a": 1,
                "why": "'Ask for a form in the shop' plus 'we cannot take applications by phone or email' — the other two are explicitly refused."
            },
            {
                "text": "Mum, practice is cancelled — the pitch is frozen. Coach says we'll train on Thursday instead. Can you pick me up at 4, an hour earlier than usual? Leo",
                "q": "What does Leo ask his mother to do?",
                "o": ["Collect him earlier than normal",
                      "Take him to Thursday's training",
                      "Buy him some new boots"],
                "a": 0,
                "why": "'pick me up at 4, an hour earlier than usual'. Thursday is information, not a request; boots are never mentioned."
            },
            {
                "text": "SCHOOL SWIMMING GALA\nTickets £3, on sale at reception. Swimmers do not need a ticket but must be at the pool by 5.30.",
                "q": "What does the notice say about the swimmers?",
                "o": ["They pay £3 like everybody else",
                      "They must arrive by 5.30",
                      "They should collect tickets from reception"],
                "a": 1,
                "why": "'Swimmers do not need a ticket but must be at the pool by 5.30' — both A and C are contradicted by the same sentence."
            }
        ]
    },
    {
        "part": "Part 2",
        "type": "match",
        "minutes": "5 questions",
        "lead_en": "Five people are looking for something. Choose the best option, A–H, for each person. There are three extra options you do not need.",
        "lead_zh": "五個人各有需求，從 A–H 選出最適合的一項（有三個選項用不到）。",
        "people": [
            {"name": "Sofia", "desc": "wants to buy a present for her father, who loves cooking"},
            {"name": "Marcus", "desc": "needs somewhere quiet in the city centre to work on his laptop for a few hours"},
            {"name": "Priya", "desc": "would like to get fitter, but does not want to join a gym"},
            {"name": "Tomas", "desc": "is looking for a one-day course at the weekend to learn a practical skill"},
            {"name": "Emma", "desc": "wants something to do with her children, aged 7 and 9, on a wet Saturday"}
        ],
        "options": [
            {"k": "A", "txt": "Hartley Library — free Wi-Fi, silent study floor, open 9 am–8 pm. Hot drinks machine on level 2."},
            {"k": "B", "txt": "Riverside Rowing Club — beginners' courses every Saturday morning. All equipment provided, £30."},
            {"k": "C", "txt": "The Kitchen Drawer — pans, knives and gadgets for people who love cooking. Free gift wrapping."},
            {"k": "D", "txt": "Westgate Leisure Centre — family fun swim with flumes, Saturdays 10–4, £4 per child."},
            {"k": "E", "txt": "Green Fingers Centre — one-day workshop: build a wooden planter for your garden. Saturdays, village hall, £25."},
            {"k": "F", "txt": "Move Well Studio — yoga and pilates classes, evenings and weekends. First class free."},
            {"k": "G", "txt": "Book Nook Café — second-hand books and homemade cake. Laptops welcome before 6 pm."},
            {"k": "H", "txt": "Hartley Photo Shop — printing, frames and camera repairs while you wait."}
        ],
        "answer": [2, 0, 5, 4, 3],
        "why": [
            "Keywords: present + father + loves cooking. C is a cookware shop with free gift wrapping — present solved. G is books and cake, nothing to do with cooking.",
            "Keywords: quiet + laptop + city centre + a few hours. A has a silent study floor and free Wi-Fi. G allows laptops but is a café, so it is not quiet — the classic trap here.",
            "Keywords: get fitter + not a gym. F offers yoga and pilates with a free first class. D is a leisure centre but it is swimming with children, not a fitness class.",
            "Keywords: one-day + weekend + practical skill. E is a single Saturday workshop where you build something with your hands. B is a course, but it runs every Saturday, not one day.",
            "Keywords: children aged 7 and 9 + wet Saturday + something to do. D is an indoor family swim with flumes. B is for adults learning to row, so age is wrong."
        ]
    },
    {
        "part": "Part 3",
        "type": "mc_passage",
        "minutes": "5 questions",
        "lead_en": "Read the text and choose the correct answer for each question.",
        "lead_zh": "讀長文，選出每題正確答案（4 選 1，共 5 題）。",
        "title": "The café where broken things get a second life",
        "passage": "On the first Saturday of every month, the back room of a community centre in Sheffield fills with people carrying broken lamps, torn jackets, silent radios and bicycles with flat tyres. This is a Repair Café, one of more than two thousand similar events now held around the world.\n\nThe idea is simple. Volunteers — retired engineers, dressmakers, students — mend whatever visitors bring, free of charge. The only cost is a part, if a new one is needed. 'We are not a shop,' says Helen Marsh, who organises the Sheffield event. 'People come for the conversation as much as for the repair. Half of them stay for an hour after their toaster has been fixed.'\n\nMarsh started the café in 2016, after reading that the average British household throws away thirty-five kilograms of electrical waste a year. Nine people came to the first session. Now more than sixty turn up each month, and there is a waiting list for the sewing table, which is always the busiest.\n\nNot everyone is convinced. 'Some of these repairs last a month,' says the owner of a repair shop two streets away, who did not want to be named. 'Then the customer comes to me anyway, and pays twice.' Others point out that most volunteers are over sixty, and that the skills they teach may disappear with them.\n\nSupporters answer with numbers. Last year the Sheffield volunteers mended 412 items, and only thirty came back. A survey of visitors found that almost two-thirds had since tried to repair something at home themselves, and a quarter had bought fewer new things as a result. Similar cafés have opened in schools, where pupils learn to solder and to sew.\n\nMarsh is careful not to sound too pleased. 'We are not solving the problem,' she says. 'A repair café is a small thing. But it changes how people think. Once you have watched someone open a kettle and find the loose wire, you stop believing that these objects are magic.'",
        "items": [
            {"q": "What happens at the Repair Café?",
             "o": ["People bring broken things to be mended.",
                   "People buy second-hand objects cheaply.",
                   "People learn how to make lamps and radios."],
             "a": 0,
             "why": "First paragraph: people carry in broken lamps, jackets, radios and bicycles. Nothing is sold and no one is taught to make things."},
            {"q": "What does Helen Marsh say about the visitors?",
             "o": ["They usually arrive with more than one object.",
                   "They often stay longer than the repair takes.",
                   "They prefer talking to the volunteers to shopping."],
             "a": 1,
             "why": "'Half of them stay for an hour after their toaster has been fixed' — the visit is social, not just practical. A is never mentioned; C is a distortion of 'come for the conversation'."},
            {"q": "What is the repair shop owner's criticism?",
             "o": ["The café takes customers away unfairly.",
                   "The repairs do not always last.",
                   "The volunteers do not charge enough."],
             "a": 1,
             "why": "'Some of these repairs last a month… then the customer comes to me anyway, and pays twice.' His complaint is about quality, not about competition."},
            {"q": "What does the survey suggest?",
             "o": ["Visitors change their behaviour after coming.",
                   "Most visitors return something the following month.",
                   "Visitors are unhappy with the quality of the repairs."],
             "a": 0,
             "why": "Two-thirds tried to repair something at home; a quarter bought fewer new things. That is changed behaviour. C contradicts the thirty returned items."},
            {"q": "What does Marsh mean by 'you stop believing that these objects are magic'?",
             "o": ["You understand how things work instead of just accepting them.",
                   "You realise that most objects cannot be repaired.",
                   "You become interested in buying older objects."],
             "a": 0,
             "why": "Magic = mysterious. Watching someone open a kettle removes the mystery, so you see objects as understandable machines. The other two options are not in the text."}
        ]
    },
    {
        "part": "Part 4",
        "type": "gapped",
        "minutes": "5 questions",
        "lead_en": "Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap. There are three extra sentences.",
        "lead_zh": "文章挖掉五句，從 A–H 選出最適合放進每個空格的一句（三句用不到）。",
        "title": "The year I learned to sail",
        "passage": "I was forty-eight when my sister gave me a sailing course for my birthday. (1) ___ I had never been on a boat smaller than a ferry, and I was fairly sure I would hate it.\n\nThe first morning was a disaster. The instructor, a patient woman of about twenty-five, asked us to capsize the boat deliberately, so that we would know what to do if it happened by accident. (2) ___ For ten minutes I sat on the upturned hull, shivering, wondering how to explain to my sister that I wanted my money back.\n\nThings improved slowly. By the third week I could tie the knots without thinking, and I had stopped shouting at my husband every time the boat leaned. (3) ___\n\nWhat surprised me most was not the sailing itself. It was the fact that, for three hours each Saturday, I could not check my phone. (4) ___ I had not realised how rarely that happened.\n\nI still sail, two years later, though badly. My sister says the course was the best present she has ever given me. (5) ___ She is right, although not for the reason she thinks: what I really learned was how to be a beginner again.",
        "sentences": [
            {"k": "A", "txt": "The water was far colder than I expected."},
            {"k": "B", "txt": "Instead, I discovered that I slept better on Saturday nights than on any other night of the week."},
            {"k": "C", "txt": "I had imagined something peaceful, with a picnic and perhaps a glass of wine."},
            {"k": "D", "txt": "There was no signal out there, and no way of pretending there was."},
            {"k": "E", "txt": "It was not the sailing, she says, but the fact that I stopped being afraid of looking stupid."},
            {"k": "F", "txt": "My husband, who had come along to watch, found this extremely funny."},
            {"k": "G", "txt": "By the end of the course I could sail a small boat alone in light winds."},
            {"k": "H", "txt": "I have since bought a boat of my own, which was probably a mistake."}
        ],
        "answer": [2, 0, 6, 3, 4],
        "why": [
            "C: the writer expected a gentle, elegant day ('picnic', 'glass of wine'), which contrasts with the next sentence, 'I was fairly sure I would hate it'. F is funny but belongs to the capsize scene, not here.",
            "A: the capsize explains the cold water, and the next sentence ('shivering') confirms it. F (husband laughing) cannot come before the writer is on the hull.",
            "G: a summary of progress at the end of the paragraph ('By the third week…'), and the next paragraph starts a new idea with 'What surprised me most'.",
            "D: 'no signal' explains why she could not check her phone; the next sentence, 'how rarely that happened', needs that explanation first.",
            "E: 'she says' picks up 'My sister says', and 'the fact that…' is then answered by 'She is right, although not for the reason she thinks'."
        ]
    },
    {
        "part": "Part 5",
        "type": "mccloze",
        "minutes": "6 questions",
        "lead_en": "Read the text below and choose the correct word for each gap.",
        "lead_zh": "克漏字選擇：每格 4 選 1。",
        "title": "The homework club",
        "passage": "When the library in Winton announced that it would open a homework club, few people expected it to be popular. The idea was to give teenagers a quiet place to study after school, with volunteers (1) ___ to help with subjects they found difficult. Within a month, forty students were (2) ___ every afternoon, and the library had to move the club into a larger room.\n\nMost of the volunteers are retired teachers. They do not (3) ___ the students' work; they ask questions until the students can find the answer themselves. 'It takes longer,' admits one volunteer, 'but it (4) ___ a real difference.'\n\nThe club is free, (5) ___ the library does ask parents to pay for printing. Attendance is highest in the weeks before exams, when the room is (6) ___ every afternoon. The only complaint comes from students who say it is sometimes too quiet to discuss their work.",
        "items": [
            {"q": "(1)", "o": ["available", "possible", "ready", "free"], "a": 0,
             "why": "'volunteers available to help' = 有空可以幫忙的人。possible 不能修飾人；ready to help 意思接近，但 ready 指「自己準備好」，不是「可被找的人」。"},
            {"q": "(2)", "o": ["attending", "arriving", "turning up", "reaching"], "a": 2,
             "why": "'forty students were turning up every afternoon' = 每天下午都出現四十個學生。attend 需要受詞（attend the club）；arrive 要加 at/in；reach 也要受詞。"},
            {"q": "(3)", "o": ["do", "correct", "repair", "mend"], "a": 1,
             "why": "'They do not correct the students' work' = 不直接改正學生的作業（而是用問問題引導）。repair / mend 用於物品。"},
            {"q": "(4)", "o": ["makes", "does", "takes", "gives"], "a": 0,
             "why": "make a difference 是固定搭配（產生影響／有差別）。do/take/give 都不接 difference。"},
            {"q": "(5)", "o": ["although", "but", "however", "despite"], "a": 1,
             "why": "逗號後面接獨立子句，用 but。although 放句首要接子句；however 後面通常加逗號且較正式；despite 接名詞。"},
            {"q": "(6)", "o": ["full", "complete", "crowded", "filled"], "a": 0,
             "why": "the room is full every afternoon = 教室客滿。complete 指「完整的」；crowded 需要 with people 較自然；filled 要加 with。"}
        ]
    },
    {
        "part": "Part 6",
        "type": "opencloze",
        "minutes": "6 questions",
        "lead_en": "Think of ONE word for each gap. There are no options. Spelling must be correct.",
        "lead_zh": "開放式填空：每格只填一個字，沒有選項。大小寫不計。",
        "title": "A letter to a pen friend",
        "passage": "Dear Katy,\nThanks for your letter — it was great to hear (1) ___ you. Sorry I haven't written for so long, but I have been busy (2) ___ my exams.\nYou asked about my summer plans. My family is going to Scotland (3) ___ the first time, and we are staying in a small house near a loch. My father says we will have to take waterproof clothes, (4) ___ case it rains every day.\nI am also trying to save money, because my friend and I want to go to a music festival in August. Tickets cost (5) ___ arm and a leg, so I have stopped buying coffee at school.\nAnyway, I had better finish — my mother is waiting (6) ___ me to help with dinner.\nWrite soon,\nNina",
        "items": [
            {"q": "(1)：it was great to hear ___ you.", "accept": ["from"], "why": "hear from somebody = 收到某人的消息。"},
            {"q": "(2)：I have been busy ___ my exams.", "accept": ["with"], "why": "be busy with + 名詞（be busy doing sth 也可以，但這裡接名詞）。"},
            {"q": "(3)：My family is going to Scotland ___ the first time.", "accept": ["for"], "why": "for the first time = 第一次，固定搭配。"},
            {"q": "(4)：take waterproof clothes, ___ case it rains.", "accept": ["in"], "why": "in case = 以防萬一，後面接子句。"},
            {"q": "(5)：Tickets cost ___ arm and a leg.", "accept": ["an"], "why": "cost an arm and a leg = 貴得要命，冠詞是 an。"},
            {"q": "(6)：my mother is waiting ___ me to help.", "accept": ["for"], "why": "wait for somebody to do something。"}
        ]
    }
]

LISTENING = [
    {
        "part": "Part 1",
        "type": "mc_groups",
        "lead_en": "For each question, choose the correct answer. In the real exam you choose between three pictures and hear each recording twice — here the pictures are described in words and you can replay the audio.",
        "lead_zh": "短對話 7 題，每題 3 選 1（真考是圖片選項 A/B/C，這裡用文字描述圖片內容）。",
        "groups": [
            {
                "audio": "audio/p1_1.mp3",
                "script": [["W", "Excuse me, is this the train to Bristol?"],
                           ["M", "It was, but there's been a change. The Bristol train now leaves from platform 6, not platform 4."],
                           ["W", "Platform 6? The screen still says 4."],
                           ["M", "They haven't updated it yet. You'd better hurry — it goes in four minutes."]],
                "items": [{"q": "Which platform should the woman go to?",
                           "o": ["Platform 4", "Platform 6", "Platform 8"], "a": 1,
                           "why": "'now leaves from platform 6, not platform 4' — the screen is out of date, so 4 is the trap."}]
            },
            {
                "audio": "audio/p1_2.mp3",
                "script": [["W", "Hello, this is Dr Patel's surgery. Your check-up on Thursday at half past three has had to be cancelled, because Dr Patel is ill. I've booked you in for Friday at ten instead. If that isn't convenient, please call us back."]],
                "items": [{"q": "When is the new appointment?",
                           "o": ["Thursday at 3.30", "Friday at 10.00", "Monday at 4.00"], "a": 1,
                           "why": "Friday at ten is the booked appointment; Thursday 3.30 is the one cancelled."}]
            },
            {
                "audio": "audio/p1_3.mp3",
                "script": [["M", "Hi, I left my bag in the changing room this morning."],
                           ["W", "What colour is it?"],
                           ["M", "Blue — a small sports bag. It has my swimming things in it."],
                           ["W", "We've got a blue bag here, but it was handed in at the pool, not in the changing room. Is there a book in it?"],
                           ["M", "Yes, a library book."],
                           ["W", "Then it's yours. You can collect it from reception after two."]],
                "items": [{"q": "Where was the bag found?",
                           "o": ["In the changing room", "At the pool", "At reception"], "a": 1,
                           "why": "'handed in at the pool, not in the changing room' — reception is only where he collects it."}]
            },
            {
                "audio": "audio/p1_4.mp3",
                "script": [["W", "Are you still having guitar lessons on Tuesdays?"],
                           ["M", "I've changed to Wednesdays. Same teacher, same time — four o'clock."],
                           ["W", "Same price?"],
                           ["M", "Actually it's two pounds more, but the teacher's really good."]],
                "items": [{"q": "What has changed about the lessons?",
                           "o": ["The day", "The teacher", "The time"], "a": 0,
                           "why": "'I've changed to Wednesdays' — the teacher and the time (four o'clock) are unchanged; only the price is mentioned as extra, not asked."}]
            },
            {
                "audio": "audio/p1_5.mp3",
                "script": [["M", "Hi, it's Rob. About the bike you wanted to buy — I've decided not to sell it after all, because my brother's taking it. Sorry. But he's selling his own bike, if you're still interested. It's newer than mine, though he wants fifty pounds more."]],
                "items": [{"q": "What does Rob say?",
                           "o": ["He has sold the bike to his brother.", "His brother is selling a bike.", "He wants more money for his bike."], "a": 1,
                           "why": "'my brother's taking it' (not buying — it is not sold yet) and 'he's selling his own bike'. The extra money is what the brother wants, not Rob."}]
            },
            {
                "audio": "audio/p1_6.mp3",
                "script": [["W", "Good morning, shoppers. The escalator to the first floor is out of order. Please use the stairs beside the café, or the lift at the back of the store. We apologise for any inconvenience."]],
                "items": [{"q": "How can customers reach the first floor?",
                           "o": ["By using the escalator", "By using the stairs beside the café", "By waiting for the escalator to be repaired"], "a": 1,
                           "why": "'use the stairs beside the café, or the lift at the back' — the escalator is out of order, and no repair time is given."}]
            },
            {
                "audio": "audio/p1_7.mp3",
                "script": [["W", "Did you hand in your trip form?"],
                           ["M", "I gave it to Mr Hale, but he says I need my parents' signature — I only signed it myself."],
                           ["W", "You'll have to take it home tonight, then. The deadline is tomorrow."]],
                "items": [{"q": "What must the boy do?",
                           "o": ["Hand the form to a different teacher", "Get a parent to sign the form", "Ask for more time to finish the form"], "a": 1,
                           "why": "'I need my parents' signature' — the form itself is already handed in; the deadline cannot be moved."}]
            }
        ]
    },
    {
        "part": "Part 2",
        "lead_en": "For each question, choose the correct answer.",
        "lead_zh": "短對話 6 題，每題 3 選 1。",
        "groups": [
            {
                "audio": "audio/p2_1.mp3",
                "script": [["W", "I was going to take the train to the airport, but it's twice the price now."],
                           ["M", "What will you do instead?"],
                           ["W", "My brother has offered to drive me. It means leaving at five in the morning, though."]],
                "items": [{"q": "How will the woman get to the airport?",
                           "o": ["By train", "Her brother will drive her", "By taxi"], "a": 1,
                           "why": "'My brother has offered to drive me' — the train is now too expensive; five in the morning is the time, not a different plan."}]
            },
            {
                "audio": "audio/p2_2.mp3",
                "script": [["M", "I went into town for a jacket, but they'd sold out in my size."],
                           ["W", "So you came back with nothing?"],
                           ["M", "Not quite — I got these boots instead. Same price as the jacket, actually."]],
                "items": [{"q": "What did the man buy?",
                           "o": ["A jacket", "Some boots", "Nothing"], "a": 1,
                           "why": "'I got these boots instead' — the jacket was sold out in his size; 'same price as the jacket' is a distractor."}]
            },
            {
                "audio": "audio/p2_3.mp3",
                "script": [["W", "Did you hear about the concert on Saturday?"],
                           ["M", "It's been moved to next month. The singer lost her voice, apparently."],
                           ["W", "That's a shame. At least the tickets are still valid."]],
                "items": [{"q": "Why has the concert been postponed?",
                           "o": ["The singer is ill", "The tickets were not selling", "The hall is being repaired"], "a": 0,
                           "why": "'The singer lost her voice' — the reason is health. The tickets remain valid, so B is not implied."}]
            },
            {
                "audio": "audio/p2_4.mp3",
                "script": [["W", "Could you water the plants while I'm away? The key's with the neighbour."],
                           ["M", "Of course. Do you want me to put the rubbish out as well?"],
                           ["W", "No, my son's doing that on Wednesday. Just the plants, thanks."]],
                "items": [{"q": "What does the woman want the man to do?",
                           "o": ["Water the plants", "Take out the rubbish", "Look after the neighbour's key"], "a": 0,
                           "why": "'Just the plants, thanks' — the rubbish is her son's job, and the key is with the neighbour, not for him to collect."}]
            },
            {
                "audio": "audio/p2_5.mp3",
                "script": [["M", "Have you decided which subject to take next year?"],
                           ["W", "I wanted to do history. My parents thought geography would be more useful. In the end I chose what my teacher suggested — chemistry."]],
                "items": [{"q": "Which subject will the girl take?",
                           "o": ["History", "Geography", "Chemistry"], "a": 2,
                           "why": "'what my teacher suggested — chemistry'. History was her own wish and geography was her parents' — both are traps."}]
            },
            {
                "audio": "audio/p2_6.mp3",
                "script": [["W", "Two tickets, please. How much is that?"],
                           ["M", "They're twelve pounds each, but students pay eight. Your son's a student, isn't he?"],
                           ["W", "He is."],
                           ["M", "Then that's twenty pounds altogether."]],
                "items": [{"q": "How much does the woman pay?",
                           "o": ["£16", "£20", "£24"], "a": 1,
                           "why": "One adult at £12 plus one student at £8 = £20. £24 is two adult tickets — the number you hear first."}]
            }
        ]
    },
    {
        "part": "Part 3",
        "type": "gapfill",
        "lead_en": "You will hear a man giving information about a bike festival. Complete each gap with ONE or TWO words.",
        "lead_zh": "聽一段獨白（自行車節活動說明），完成 6 個空格，每格 1–2 個字。",
        "audio": "audio/p3.mp3",
        "script": [["M", "Good morning, and welcome to the Winton Bike Festival. Before we start, here is some information for the day."],
                   ["M", "The festival opens at nine and finishes at six, when the park closes. The first race begins at eleven, by the main gate, and there are races for all ages."],
                   ["M", "If you don't have a bike, you can hire one for two pounds an hour from the tent near the lake. Children under eight must wear a helmet at all times — no exceptions."],
                   ["M", "Food and drinks are available from the café all day, and the prize-giving will take place in the big tent at five o'clock."],
                   ["M", "Finally, please put your rubbish in the bins near the entrance. Enjoy your day."]],
        "passage": "The festival opens at nine and finishes at (1) ___ , when the park closes. The first race begins at (2) ___ , by the main gate. If you don't have a bike, you can hire one for (3) ___ pounds an hour from the tent near the lake. Children under (4) ___ must wear a helmet at all times. The prize-giving will take place in the big (5) ___ at five o'clock. Finally, please put your rubbish in the (6) ___ near the entrance.",
        "items": [
            {"q": "(1) finishes at ___", "accept": ["six", "6", "6.00", "six o'clock"], "why": "'finishes at six, when the park closes' — the opening time, nine, is the number you hear first."},
            {"q": "(2) first race begins at ___", "accept": ["eleven", "11", "11.00", "eleven o'clock"], "why": "'The first race begins at eleven, by the main gate' — the gate is the place, not the time."},
            {"q": "(3) hire a bike for ___ pounds an hour", "accept": ["two", "2", "£2"], "why": "'for two pounds an hour' — the tent and the lake are location details."},
            {"q": "(4) children under ___ must wear a helmet", "accept": ["eight", "8"], "why": "'Children under eight must wear a helmet at all times' — under eight, not eight and under."},
            {"q": "(5) prize-giving in the big ___", "accept": ["tent"], "why": "'in the big tent at five o'clock' — the café is where food is sold, the tent is where prizes are given."},
            {"q": "(6) rubbish in the ___ near the entrance", "accept": ["bins", "bin", "bins."], "why": "'put your rubbish in the bins near the entrance' — plural in the recording, but bin is accepted."}
        ]
    },
    {
        "part": "Part 4",
        "type": "mc",
        "lead_en": "Listen to the interview and choose the correct answer for each question.",
        "lead_zh": "聽一段訪問，回答 6 題（每題 3 選 1）。",
        "audio": "audio/p4.mp3",
        "script": [["M", "My guest today is Amara Osei, who is seventeen and has just started a running club for younger children in her town. Amara, why running?"],
                   ["W", "My brother was a good runner and I wanted to be like him. But there was no club for under-twelves anywhere near us, so I started one."],
                   ["M", "How did you begin?"],
                   ["W", "I asked my PE teacher if we could use the school field on Saturdays. She said yes, but only if a teacher stayed. In the end two parents offered to help, so we didn't need her."],
                   ["M", "How many children come?"],
                   ["W", "We started with six. Now there are about thirty, and I've had to stop taking new members until we find more helpers."],
                   ["M", "What's the hardest part?"],
                   ["W", "Planning. I thought I'd just turn up and run, but you have to think about the slowest child as much as the fastest. Nobody wants to be left behind."],
                   ["M", "And what about your own running?"],
                   ["W", "I train four times a week. My times have improved, but I've missed a few competitions because the club takes up my Saturdays."],
                   ["M", "What would you like to do next?"],
                   ["W", "I'd like to be a coach one day. Not a famous runner — a coach. I've learned more from watching other people run than from racing."]],
        "items": [
            {"q": "Why did Amara start the club?",
             "o": ["Her brother asked her to.", "There was nothing suitable for younger children.", "Her school wanted a new sports club."],
             "a": 1,
             "why": "'there was no club for under-twelves anywhere near us, so I started one'. Her brother was her inspiration, not the reason."},
            {"q": "Who helps her run the club?",
             "o": ["A PE teacher", "Two parents", "Her brother"],
             "a": 1,
             "why": "'two parents offered to help, so we didn't need her' — the teacher gave permission but does not attend."},
            {"q": "What does Amara say about the number of children?",
             "o": ["It has grown faster than she expected.", "She has had to stop accepting new ones.", "It has stayed the same since the first week."],
             "a": 1,
             "why": "'I've had to stop taking new members until we find more helpers' — B is what she says now; A is not stated directly."},
            {"q": "What does she find most difficult?",
             "o": ["Planning for children of different abilities", "Finding somewhere to train", "Getting up early on Saturdays"],
             "a": 0,
             "why": "'you have to think about the slowest child as much as the fastest' — planning, not facilities or early starts."},
            {"q": "What has she given up because of the club?",
             "o": ["Her own training", "Some competitions", "Her school work"],
             "a": 1,
             "why": "'I've missed a few competitions because the club takes up my Saturdays' — she still trains four times a week, so A is wrong."},
            {"q": "What does she want to do in the future?",
             "o": ["Become a famous runner", "Become a coach", "Start a bigger club"],
             "a": 1,
             "why": "'I'd like to be a coach one day. Not a famous runner — a coach.' The negative correction is the giveaway."}
        ]
    },

]

WRITING = [
    {
        "part": "Part 1",
        "minutes": "about 20 minutes",
        "words": "about 100 words",
        "task_en": "Your English friend Sam has invited you to a party on Saturday, but you cannot go. Write an email to Sam. In your email:",
        "notes": [
            "thank Sam for the invitation",
            "explain why you cannot come",
            "suggest another day to meet",
            "ask what present Sam would like"
        ],
        "task_zh": "回一封 email 給朋友 Sam：道謝、說明不能去的原因、提議改天見面、問對方想要什麼禮物。約 100 字。",
        "sample": "Hi Sam,\n\nThanks so much for inviting me to your party on Saturday — it was really kind of you to think of me.\n\nUnfortunately I can't come, because my grandparents are visiting from Taichung that weekend and we're all going out for dinner together. I'm really sorry to miss it.\n\nCould we meet the following weekend instead? I'd love to hear how the party went, and I still owe you a coffee from last month.\n\nOne more thing — what present would you like? I was thinking of a book, but tell me if there's something else you'd prefer.\n\nHave a great time on Saturday!\n\nBest wishes,\nSerina",
        "checklist": [
            "四個提示都寫到了嗎？（道謝／原因／改天／禮物）",
            "有開頭稱呼（Hi Sam,）和結尾（Best wishes,）嗎？",
            "原因有具體細節嗎？（只寫 I'm busy 會扣分）",
            "字數 90–110 之間嗎？"
        ]
    },
    {
        "part": "Part 2",
        "minutes": "about 25 minutes",
        "words": "about 100 words",
        "task_en": "Choose ONE of these two tasks. Write your answer in about 100 words.",
        "task_zh": "兩題選一題寫，約 100 字。",
        "options": [
            {"k": "Article", "task": "A magazine for young people is asking readers: What is the best way to spend a free afternoon? Write us an article, saying what you like doing and why."},
            {"k": "Story", "task": "Your English teacher has asked you to write a story for the school magazine. Your story must begin with this sentence: 'As soon as I opened the door, I knew something was wrong.'"}
        ],
        "sample": "**Article**\n\nThe best free afternoon\n\nIf I have a free afternoon, I go to the sports ground near my house. I take a football and practise shooting for about an hour, then I sit on the grass and read.\n\nWhy is this the best way to spend an afternoon? First, because it costs nothing. Second, because you are outside instead of looking at a screen. When I go home, I feel tired but happy, and I sleep much better that night.\n\nSome people prefer shopping or computer games. For me, a ball, a book and some sunshine are enough. Try it — you will be surprised how long an afternoon can last.\n\n**Story**\n\nAs soon as I opened the door, I knew something was wrong. The kitchen light was on, but nobody was there, and my mother's shoes were lying by the fridge.\n\nI called her name. Nothing. Then I heard a small noise from the garden and saw her, sitting on the step with a torch, trying to fix the tap.\n\n'Don't laugh,' she said. 'I watched a video.'\n\nWe fixed it together in the end, with a wet towel and a lot of advice from me. She still says it was her idea.",
        "checklist": [
            "只寫一題（Article 或 Story），不要兩題都寫",
            "Article 要有明確主題句，Story 要用指定開頭句",
            "至少用一個連接詞（because / although / however / so）",
            "過去式動詞有檢查嗎？（Story 全篇過去式）"
        ]
    }
]

# ---------------------------------------------------------------------------
# 2026-12 加長版 Listening 腳本（原本每段只有 15-22 秒，正式 PET 約 35-45 秒）
# 只換 script，題目與答案不變；音檔需重新產生。
# ---------------------------------------------------------------------------
_EXTRA_SCRIPTS = {
    "audio/p1_1.mp3": [
        ["W", "Excuse me, is this the train to Bristol?"],
        ["M", "It was, but there's been a change. The Bristol train now leaves from platform 6, not platform 4."],
        ["W", "Platform 6? The screen still says 4."],
        ["M", "They haven't updated it yet. It's been like that all morning."],
        ["W", "Do I need to change my ticket?"],
        ["M", "No, your ticket's fine. Just show it at the barrier."],
        ["W", "And it goes in four minutes, you said?"],
        ["M", "Four minutes. You'd better hurry — it's the far end of the platform."],
        ["W", "Thank you. Platform 6, then."],
    ],
    "audio/p1_2.mp3": [
        ["W", "Hello, this is Dr Patel's surgery. Your check-up on Thursday at half past three has had to be cancelled, because Dr Patel is ill. I've booked you in for Friday at ten instead, with the same doctor. If that isn't convenient, please call us back before Thursday lunchtime. Please bring a list of any medicines you're taking, as the computer system is being updated and we can't see your notes."],
    ],
    "audio/p1_3.mp3": [
        ["M", "Hi, I left my bag in the changing room this morning."],
        ["W", "What colour is it?"],
        ["M", "Blue — a small sports bag. It has my swimming things in it."],
        ["W", "And when did you notice it was missing?"],
        ["M", "After my swim, about eleven. I thought I'd left it by the showers."],
        ["W", "We've got a blue bag here, but it was handed in at the pool, not in the changing room. Is there a book in it?"],
        ["M", "Yes, a library book. And a pair of goggles."],
        ["W", "Then it's yours. You can collect it from reception after two — we're closed for lunch until then."],
    ],
    "audio/p1_4.mp3": [
        ["W", "Are you still having guitar lessons on Tuesdays?"],
        ["M", "I've changed to Wednesdays. Same teacher, same time — four o'clock."],
        ["W", "Why the change?"],
        ["M", "Football practice moved to Tuesday, so I couldn't do both."],
        ["W", "Same price?"],
        ["M", "Actually it's two pounds more, but the teacher's really good."],
        ["W", "I might join you. Is there room in the class?"],
        ["M", "One place, I think. Ask at the office."],
    ],
    "audio/p1_5.mp3": [
        ["M", "Hi, it's Rob. About the bike you wanted to buy — I've decided not to sell it after all, because my brother's taking it. Sorry about that. But he's selling his own bike, if you're still interested. It's newer than mine, though he wants fifty pounds more. Give me a call tonight and I'll send you a photo. I'm out tomorrow, so tonight's best."],
    ],
    "audio/p1_6.mp3": [
        ["W", "Good morning, shoppers. The escalator to the first floor is out of order. Please use the stairs beside the café, or the lift at the back of the store. The lift is small, so if you have a pushchair, the stairs may be quicker. The first-floor café is open as usual, and staff at the desk can help you carry anything heavy. We apologise for any inconvenience."],
    ],
    "audio/p1_7.mp3": [
        ["W", "Did you hand in your trip form?"],
        ["M", "I gave it to Mr Hale, but he says I need my parents' signature — I only signed it myself."],
        ["W", "Didn't you read the letter? It was on the second page."],
        ["M", "I did read it. I just forgot."],
        ["W", "You'll have to take it home tonight, then. The deadline is tomorrow."],
        ["M", "What if my mum's working late?"],
        ["W", "Then get your dad to sign it. Anyone at home will do."],
    ],
    "audio/p2_1.mp3": [
        ["W", "I was going to take the train to the airport, but it's twice the price now."],
        ["M", "What will you do instead?"],
        ["W", "My brother has offered to drive me. It means leaving at five in the morning, though."],
        ["M", "Five? The flight's at nine, isn't it?"],
        ["W", "It is, but he wants to miss the traffic on the ring road."],
        ["M", "Fair enough. Shall I book a taxi in case he changes his mind?"],
        ["W", "No need. He never changes his mind."],
    ],
    "audio/p2_2.mp3": [
        ["M", "I went into town for a jacket, but they'd sold out in my size."],
        ["W", "So you came back with nothing?"],
        ["M", "Not quite — I got these boots instead. Same price as the jacket, actually."],
        ["W", "They're nice. Are they waterproof?"],
        ["M", "The shop said they were, but the label doesn't mention it."],
        ["W", "Keep the receipt, then. And the jacket?"],
        ["M", "They're getting more in next week. I'll go back on Saturday."],
    ],
    "audio/p2_3.mp3": [
        ["W", "Did you hear about the concert on Saturday?"],
        ["M", "It's been moved to next month. The singer lost her voice, apparently."],
        ["W", "That's a shame. At least the tickets are still valid."],
        ["M", "They are, but I can't go next month — I'm away that week."],
        ["W", "Can you get your money back?"],
        ["M", "Only if I ask before Friday. I'll do it online tonight."],
        ["W", "Let me know if it works. I might do the same."],
    ],
    "audio/p2_4.mp3": [
        ["W", "Could you water the plants while I'm away? The key's with the neighbour."],
        ["M", "Of course. Do you want me to put the rubbish out as well?"],
        ["W", "No, my son's doing that on Wednesday. Just the plants, thanks."],
        ["M", "How often? They looked a bit dry last time."],
        ["W", "Every other day. The ones by the window need more than the others."],
        ["M", "And the neighbour knows I'm coming?"],
        ["W", "I'll tell her tonight. She's in after six."],
    ],
    "audio/p2_5.mp3": [
        ["M", "Have you decided which subject to take next year?"],
        ["W", "I wanted to do history. My parents thought geography would be more useful."],
        ["M", "And what did your teacher say?"],
        ["W", "She said I was strongest in science, actually."],
        ["M", "So which one did you pick?"],
        ["W", "In the end I chose what my teacher suggested — chemistry."],
        ["M", "History will still be there if you change your mind."],
    ],
    "audio/p2_6.mp3": [
        ["W", "Two tickets, please. How much is that?"],
        ["M", "They're twelve pounds each, but students pay eight. Your son's a student, isn't he?"],
        ["W", "He is. Do I need to show anything?"],
        ["M", "His student card, at the door. And is he under sixteen?"],
        ["W", "He's fifteen."],
        ["M", "Then that's twenty pounds altogether."],
        ["W", "Can I pay by card?"],
        ["M", "Card or cash, both fine."],
    ],
}

for _p in LISTENING:
    for _g in (_p.get("groups") or []):
        _s = _EXTRA_SCRIPTS.get(_g.get("audio"))
        if _s:
            _g["script"] = _s
