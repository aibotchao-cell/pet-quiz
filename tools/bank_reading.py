# -*- coding: utf-8 -*-
"""PET 全真模擬考 — 閱讀題庫（可抽題）。

每個 set 都有固定 id，抽題時只換組合；題目 id 永久不變，
所以作答紀錄（依 id 存）在換題後仍然對得上。
"""

# ---------------- Reading Part 1：短訊息（單題獨立，可抽 5 題） ----------------
R1_ITEMS = [
    {
        "id": "r1x06",
        "q": "What will be different on Wednesdays?",
        "notice": "SCHOOL LIBRARY\nFrom Monday 4 March the library will close at 5 pm on Wednesdays.\nOpening hours on all other days stay the same.",
        "o": ["It will open later.", "It will close earlier.", "It will be closed all day."],
        "a": 1,
        "why": "'close at 5 pm on Wednesdays' — closing time moves earlier on that one day; opening hours otherwise unchanged, so B.",
    },
    {
        "id": "r1x07",
        "q": "What are buyers told to do?",
        "notice": "BIKE SALE\nSaturday 10 am – 2 pm, car park behind the sports hall.\nCash only — we cannot accept cards.\nAll bikes checked before sale.",
        "o": ["Bring cash.", "Arrive before 10 am.", "Book a bike in advance."],
        "a": 0,
        "why": "'Cash only — we cannot accept cards' is the instruction. No booking mentioned; arriving early is advice, not a rule.",
    },
    {
        "id": "r1x08",
        "q": "What does the notice say about adults?",
        "notice": "SWIMMING POOL\nChildren under 8 must be with an adult at all times.\nOne adult may supervise a maximum of two children.",
        "o": ["They must swim with the children.", "They can bring two children each.", "They cannot enter the small pool."],
        "a": 1,
        "why": "'One adult may supervise a maximum of two children' = 一位大人最多帶兩個。'with an adult' 不等於一定要一起下水。",
    },
    {
        "id": "r1x09",
        "q": "What should customers know?",
        "notice": "THE CORNER CAFÉ\nHot food: last orders 30 minutes before we close.\nDrinks and cakes are served until closing time.",
        "o": ["Hot food stops before the café closes.", "The café closes earlier in winter.", "Cakes are only sold in the morning."],
        "a": 0,
        "why": "'last orders 30 minutes before we close' — 熱食比打烊早 30 分鐘停賣，飲料蛋糕到打烊。",
    },
    {
        "id": "r1x10",
        "q": "What is the problem with the tennis courts?",
        "notice": "TENNIS COURTS\nBook and pay online — the office no longer takes bookings.\nCourts 3 and 4 are closed this week while the surface is repaired.",
        "o": ["Two courts cannot be used.", "The office is closed all week.", "Bookings must be made by phone."],
        "a": 0,
        "why": "'Courts 3 and 4 are closed this week' — 兩面場地停用。辦公室只是不再受理預約，不是關閉。",
    },
    {
        "id": "r1x11",
        "q": "What does the club want members to do?",
        "notice": "FILM CLUB — THURSDAY 7.30\nNo film has been chosen for this week.\nCome with a DVD and vote for what we watch.\nBringing a DVD does not guarantee it will be shown.",
        "o": ["Choose the film in advance.", "Bring a DVD to the meeting.", "Pay for the film they watch."],
        "a": 1,
        "why": "'Come with a DVD and vote' — 帶片來投票。最後一句說明帶了不一定播，所以不是「事先決定」。",
    },
    {
        "id": "r1x12",
        "q": "What should passengers do?",
        "notice": "RAIL UPDATE\nEngineering work this weekend: buses replace trains between Ashford and Dover.\nJourneys will take about 40 minutes longer.",
        "o": ["Change trains at Ashford.", "Allow extra time for the journey.", "Buy tickets on the bus."],
        "a": 1,
        "why": "'Journeys will take about 40 minutes longer' → 要多留時間。是巴士取代火車，不必換車；購票方式沒提。",
    },
    {
        "id": "r1x13",
        "q": "How much does a student pay to see a special exhibition?",
        "notice": "CITY MUSEUM\nEntry to the museum is free.\nSpecial exhibitions: £6 (students £3).\nClosed Mondays.",
        "o": ["Nothing.", "£3.", "£6."],
        "a": 1,
        "why": "免費的是常設展；特展全票 £6、學生 £3，題目問學生 → £3。",
    },
    {
        "id": "r1x14",
        "q": "Who can apply for the job?",
        "notice": "PART-TIME HELP WANTED\nWeekend assistant at Bell's Bookshop.\nYou must be 16 or over.\nAsk at the counter for an application form.",
        "o": ["Anyone who likes books.", "People aged 16 and above.", "People who can work every day."],
        "a": 1,
        "why": "'You must be 16 or over' — 16 歲以上。只有週末，所以不是每天。",
    },
    {
        "id": "r1x15",
        "q": "What must people do to use the hall?",
        "notice": "COMMUNITY HALL\nBookings must be made at least two weeks before your event.\nKeys are collected from the caretaker on the day.",
        "o": ["Book well before the event.", "Collect the key a week early.", "Pay the caretaker in cash."],
        "a": 0,
        "why": "'at least two weeks before' = 最晚活動前兩週要訂；鑰匙是當天拿，不是提前一週。",
    },
]

# ---------------- Reading Part 2：配對（整套抽） ----------------
R2_SETS = [
    {
        "id": "r2x02",
        "lead_en": "Five people want to join an evening class. Read the descriptions of eight classes. Decide which class would be most suitable for each person.",
        "lead_zh": "五個人想上夜間課程，從八門課中選最適合的（8 選 5，每個選項只能用一次）。",
        "people": [
            {"name": "Marta", "desc": "wants to cook simple meals for her family without spending a lot of money"},
            {"name": "Dev", "desc": "would like to try painting, but has no materials of his own"},
            {"name": "Ruth", "desc": "is looking for a class where she can practise speaking Spanish with other learners"},
            {"name": "Callum", "desc": "needs a class that finishes late because he works until 8 pm"},
            {"name": "Nadia", "desc": "wants to make her own clothes and repair things she already owns"},
        ],
        "options": [
            {"k": "A", "txt": "Everyday Cooking — cheap, healthy meals using basic ingredients. Tuesdays 6–7.30 pm. £5 per class."},
            {"k": "B", "txt": "Spanish Conversation — for people who already know the basics. Thursdays 7–8.30 pm. Small groups only."},
            {"k": "C", "txt": "Sewing and Repairs — bring your own machine or use ours. Learn to mend clothes and make simple items. Mondays 6.30–8 pm."},
            {"k": "D", "txt": "Phone Photography — improve the pictures you take with the camera you already have. Wednesdays 8.15–9.45 pm."},
            {"k": "E", "txt": "Painting for Beginners — watercolours, all materials provided. Tuesdays 8.15–9.45 pm."},
            {"k": "F", "txt": "Restaurant Cooking — advanced techniques with a professional chef. Thursdays 6–8 pm. £60 per class."},
            {"k": "G", "txt": "Spanish for Travellers — holiday phrases from scratch. Wednesdays 6–7.30 pm."},
            {"k": "H", "txt": "Furniture Restoration — bring an old chair or table and learn how to repair it. Saturdays 10 am–12 pm."},
        ],
        "answer": [0, 4, 1, 3, 2],
        "why": [
            "Marta：便宜＋簡單家常菜 → A（£5、basic ingredients）。F 是高級餐廳技法且 £60。",
            "Dev：想嘗試畫畫但沒有材料 → E（Painting for Beginners，all materials provided）。G 是手機攝影，與繪畫無關。",
            "Ruth：已經會基礎、要練口說 → B（already know the basics + conversation）。G 是從零開始的旅遊會話。",
            "Callum：要 8pm 後才到得了 → D（8.15 開始）。B 是 7pm、A 是 6pm，都太早。",
            "Nadia：做衣服＋修補舊物 → C（mend clothes, make simple items）。H 是修家具，不是衣服。",
        ],
    },
    {
        "id": "r2x03",
        "lead_en": "Five people are looking for somewhere to stay for a weekend. Read the descriptions of eight places. Decide which place would suit each person best.",
        "people": [
            {"name": "The Ahmed family", "desc": "have two young children and want a place with a pool and a kitchen"},
            {"name": "Jon", "desc": "is travelling alone and wants to meet other people in the evenings"},
            {"name": "Priya and Sam", "desc": "want somewhere quiet in the countryside and are happy to walk everywhere"},
            {"name": "Ellie", "desc": "is coming with her dog and needs parking for a large van"},
            {"name": "Mr Owen", "desc": "has difficulty with stairs and wants to be close to the town centre"},
        ],
        "options": [
            {"k": "A", "txt": "Riverside Cottages — two-bedroom cottages with kitchen. Swimming pool open May–September. Parking for one car."},
            {"k": "B", "txt": "The Bridge Hostel — shared rooms and a large kitchen. Music and games in the common room every evening."},
            {"k": "C", "txt": "Hilltop Farm — three miles from the nearest village, no road access, paths only. Very quiet."},
            {"k": "D", "txt": "Station Lodge — ground-floor rooms, two minutes from the station and five from the shops. Small car park, no vans."},
            {"k": "E", "txt": "Oakfield House — dogs welcome, large gravel parking area, ten minutes' walk from the beach."},
            {"k": "F", "txt": "The Old Mill — luxury rooms, no children under 12, restaurant on site."},
            {"k": "G", "txt": "Seaview Flats — self-catering flats with kitchens, sea views, free parking for two vehicles."},
            {"k": "H", "txt": "Market Square Hotel — in the town centre but up three flights of stairs, no lift."},
        ],
        "answer": [0, 1, 2, 4, 3],
        "why": [
            "Ahmed 一家：兩個小孩＋泳池＋廚房 → A（pool + kitchen，且沒有限制小孩）。F 不接受 12 歲以下。",
            "Jon：一個人、晚上想認識人 → B（hostel，common room 每晚有活動）。",
            "Priya & Sam：鄉間安靜、願意走路 → C（no road access, paths only）。",
            "Ellie：帶狗＋大 van 要停車 → E（dogs welcome + large parking area）。D 明確不接受 van。",
            "Mr Owen：爬樓梯有困難、要近市中心 → D（ground-floor rooms，離商店 5 分鐘）。H 在市中心但要爬三層、沒電梯。",
        ],
    },
    {
        "id": "r2x04",
        "lead_en": "Five students want to do a Saturday activity. Read the descriptions of eight clubs. Decide which club would suit each student best.",
        "people": [
            {"name": "Tomas", "desc": "wants to do something outdoors that does not cost anything"},
            {"name": "Leila", "desc": "enjoys making things and would like to sell what she makes"},
            {"name": "Ben", "desc": "is new at school and wants an activity where he will talk to people"},
            {"name": "Amara", "desc": "is good at science and would like to compete against other schools"},
            {"name": "Jack", "desc": "has to look after his little brother on Saturday mornings"},
        ],
        "options": [
            {"k": "A", "txt": "Running Club — meet at the park gates, 9 am, free. All speeds welcome; runs are planned by members."},
            {"k": "B", "txt": "Craft Market Club — make jewellery and cards, then sell them at the monthly school market. £2 a week for materials."},
            {"k": "C", "txt": "Debating Society — practise arguing both sides of a question. New members paired with an older student."},
            {"k": "D", "txt": "Science Challenge — build and test machines, then enter the regional competition in June."},
            {"k": "E", "txt": "Chess Club — quiet games in the library, all levels, no fees."},
            {"k": "F", "txt": "Family Sports Morning — parents and younger children welcome; older students can help as coaches."},
            {"k": "G", "txt": "Photography Walk — borrow a camera and photograph the town. £3 per session."},
            {"k": "H", "txt": "School Garden — grow vegetables; the produce is sold to parents. Tools provided."},
        ],
        "answer": [0, 1, 2, 3, 5],
        "why": [
            "Tomas：戶外、免費 → A（park gates, free）。G 也是戶外但要 £3；H 是種菜，不算他說的「戶外活動」但收費？H 沒收費，可是題幹要 outdoor 且 free，A 最直接（跑步、公園、免費）。",
            "Leila：做東西＋想賣 → B（make then sell at market）。H 也賣，但賣的是蔬菜不是她做的東西。",
            "Ben：新來、想跟人講話 → C（debating，新成員會配對學長）。E 西洋棋很安靜。",
            "Amara：擅長科學、想跟別校比 → D（regional competition）。",
            "Jack：週六早上要顧弟弟 → F（younger children welcome，可帶弟弟一起去）。",
        ],
    },
]

# ---------------- Reading Part 3：長文（整套抽，5 題） ----------------
R3_SETS = [
    {
        "id": "r3x02",
        "title": "The village that bought its own bus",
        "lead_en": "Read the article about a village bus service, then answer the questions.",
        "lead_zh": "讀一篇關於村莊巴士的文章，選出每題正確答案（4 選 1，共 5 題）。",
        "passage": """When the last bus company stopped serving Netherby, the village lost its only public transport. The nearest supermarket was nine miles away, and the timetable had been the only way for many older residents to get to a doctor's appointment.

The parish council's first idea was to ask the county for money. The county said it had none. The second idea, suggested by a retired mechanic named Alan Pryce, was to buy a minibus themselves. 'Everyone laughed,' he remembers. 'Then we worked out that a second-hand bus cost less than the village spent on taxis in a year.'

The bus was bought with £14,000 raised at car boot sales, quiz nights and a sponsored walk. A rota of fourteen volunteer drivers, all over sixty, was drawn up. Passengers pay one pound a journey, and the bus runs to the supermarket on Tuesdays and to the hospital on Thursdays. On Fridays it goes wherever the passengers ask — last month that meant a garden centre, and the month before, a fish market on the coast.

Not everyone was enthusiastic. The county council pointed out that the service is not licensed to carry the public, and that volunteers are not subject to the same safety checks as professional drivers. Pryce accepts this, but says the alternative was no service at all: 'We are not trying to replace a bus company. We are trying to get Mrs Hughes to her sister's.'

Two neighbouring villages have now started similar schemes, and a national charity has published a guide based on Netherby's experience. The guide is careful to point out that the model depends on having people with time, a garage willing to do cheap repairs, and passengers who are patient. 'It works here,' says Pryce, 'because it is small and everyone knows everyone. If you tried it in a town, the paperwork would kill you.'""",
        "items": [
            {
                "q": "Why did the parish council first contact the county council?",
                "o": ["to complain about the bus company", "to ask for financial help", "to borrow a minibus", "to find volunteer drivers"],
                "a": 1,
                "why": "'ask the county for money. The county said it had none' → 要錢被拒。",
            },
            {
                "q": "What surprised people about Alan Pryce's idea?",
                "o": ["A bus could be bought so cheaply.", "The council already owned a bus.", "Taxis were more popular than buses.", "Drivers were easy to find."],
                "a": 0,
                "why": "'Everyone laughed… a second-hand bus cost less than the village spent on taxis in a year' → 便宜到難以置信。",
            },
            {
                "q": "What happens on Fridays?",
                "o": ["The bus goes to the hospital.", "The bus stays in the village.", "Passengers choose the destination.", "The bus is used for shopping only."],
                "a": 2,
                "why": "'it goes wherever the passengers ask' — 乘客決定去哪裡。",
            },
            {
                "q": "What is the county council's criticism?",
                "o": ["The drivers are too old.", "The fares are too low.", "The service is not officially approved.", "The bus is not safe."],
                "a": 2,
                "why": "'not licensed to carry the public' + 志工未受同樣的安全檢查 → 對外用語是「未經許可營運」，不是直接說車不安全。",
            },
            {
                "q": "What does Pryce say about copying the idea in a town?",
                "o": ["It would need more money.", "It would be too much bureaucracy.", "It would attract too many passengers.", "It would need professional drivers."],
                "a": 1,
                "why": "'the paperwork would kill you' — 文書作業（官僚流程）會壓垮你 = too much bureaucracy。",
            },
        ],
    },
    {
        "id": "r3x03",
        "title": "Learning to fail better",
        "lead_en": "Read the article about a school robotics club, then answer the questions.",
        "lead_zh": "讀一篇關於學校機器人社團的文章，選出每題正確答案（4 選 1，共 5 題）。",
        "passage": """The first robot built by the Year 9 team at Cranford School did not move. It did not even switch on. The team had spent six weeks on it. 'We wanted to give up,' says Maya, now 15. 'Mr Haddad said, "Fine. But first write down every reason it failed."'

That instruction turned out to be the most useful thing anyone taught them. The list filled two pages and included three mistakes they would have made again in the next robot. The club now begins every project with a 'what went wrong last time' session, and keeps the lists in a folder that new members are encouraged to read.

Competition rules, however, do not reward reflection. Teams are judged on whether the robot completes the task, and Cranford has never finished higher than eleventh. Mr Haddad is unbothered. 'The competition is a deadline, not the point,' he says. 'If we won, parents would think we were doing something special. We are not. We are teaching children that being wrong is information.'

Not all the students agree. Two members left last year for a club at a nearby school that has won the regional final three times. 'I want to build things that work,' one of them told the school newspaper. 'Here we spend half our time talking about why things didn't.'

The evidence, though, is on Mr Haddad's side — at least according to a study of 4,000 secondary students, which found that those who were asked to analyse their own failed work improved more over a year than those who were simply told the right answer. The researchers suggest the effect comes from ownership: correcting someone else's mistake teaches you the correction, while finding your own teaches you how to look.

Cranford's current team has just finished its best robot yet. It moved on the first attempt, and completed two of the five tasks. Maya is pleased. 'Last year I would have called that a failure,' she says. 'Now I call it data.'""",
        "items": [
            {
                "q": "What did Mr Haddad ask the team to do after the first robot failed?",
                "o": ["start again immediately", "explain the failure in writing", "build a simpler robot", "ask another team for help"],
                "a": 1,
                "why": "'write down every reason it failed' → 用寫的把失敗原因列出來。",
            },
            {
                "q": "How does the club use the lists now?",
                "o": ["They are sent to parents.", "They are used to mark new members.", "They are read by new members.", "They are entered into the competition."],
                "a": 2,
                "why": "'keeps the lists in a folder that new members are encouraged to read'。",
            },
            {
                "q": "How does Mr Haddad feel about not winning?",
                "o": ["He is embarrassed.", "He thinks the competition is unfair.", "He does not mind.", "He plans to enter a different competition."],
                "a": 2,
                "why": "'Mr Haddad is unbothered' + 'the competition is a deadline, not the point' → 不在意。",
            },
            {
                "q": "Why did two students leave?",
                "o": ["They wanted to win prizes.", "They preferred a club that builds working robots.", "They did not like Mr Haddad.", "Their parents made them change schools."],
                "a": 1,
                "why": "'I want to build things that work' — 他們想去真的做出能動的東西的社團（那間常贏）。",
            },
            {
                "q": "What does the study suggest?",
                "o": ["Students learn more by finding their own mistakes.", "Competitions harm students' confidence.", "Teachers should correct work quickly.", "Older students learn faster than younger ones."],
                "a": 0,
                "why": "'finding your own teaches you how to look' — 自己找出錯誤學得更多。研究也說「只被告知正確答案」效果較差。",
            },
        ],
    },
    {
        "id": "r3x04",
        "title": "Why I started running at forty",
        "lead_en": "Read the article about taking up a sport later in life, then answer the questions.",
        "lead_zh": "讀一篇關於中年才開始運動的文章，選出每題正確答案（4 選 1，共 5 題）。",
        "passage": """I was forty-one when my doctor said the word 'sedentary' as if it were a diagnosis. I had two children, a job that involved sitting, and a memory of being sporty at school that felt like it belonged to someone else.

My first run lasted four minutes. I had bought expensive shoes because I thought that was what people did, and I ran along the canal in the rain, and I hated every second. What made me go out again two days later was not motivation. It was that I had told my daughter I was going to.

The first month was mostly about learning to be bad at something in public. Runners are, on the whole, a forgiving group: the ones who pass you nod, and nobody has ever commented on my speed. The harder audience was internal. Every time I stopped to walk, a voice said I was not really a runner.

That voice quietened after about six weeks, when I noticed I was looking forward to Thursdays. By then the changes were small and unglamorous: I slept better, I stopped getting out of breath on the stairs, and I could carry both shopping bags at once. Nothing about my body looked different, which surprised me, because every article I had read promised visible results in a fortnight.

Two years on, I have run one half-marathon, badly, and I no longer think of myself as someone who cannot run. That is the real prize. The fitness came along on its own.

My advice to anyone starting at my age is to ignore the plans online that begin with 'week one: 5 km'. Find a route you like, go slower than feels sensible, and tell someone you are doing it. And if you miss a week — you will — do not treat it as the end of anything.""",
        "items": [
            {
                "q": "What made the writer go running a second time?",
                "o": ["The doctor's warning", "A promise made to her daughter", "The new shoes she had bought", "A plan she found online"],
                "a": 1,
                "why": "'I had told my daughter I was going to' → 對女兒的承諾，不是動機或醫生的話。",
            },
            {
                "q": "What was difficult during the first month?",
                "o": ["Other runners were unfriendly.", "The weather was bad.", "She felt she was not a real runner.", "She could not find a good route."],
                "a": 2,
                "why": "'The harder audience was internal… a voice said I was not really a runner' — 困難是自我懷疑，不是別人。",
            },
            {
                "q": "What surprised her after six weeks?",
                "o": ["how much weight she lost", "that she looked forward to running", "how fast she had become", "that her daughter wanted to join her"],
                "a": 1,
                "why": "'I was looking forward to Thursdays' + 'Nothing about my body looked different, which surprised me'。",
            },
            {
                "q": "What does she say about visible results?",
                "o": ["They came faster than expected.", "They never came.", "They were less important than expected.", "They were the reason she continued."],
                "a": 2,
                "why": "'That is the real prize. The fitness came along on its own' — 真正的收穫是心態，外型不是重點。",
            },
            {
                "q": "What is her main advice?",
                "o": ["Follow a training plan exactly.", "Start with a long distance.", "Run with a group.", "Go gently and tell someone about it."],
                "a": 3,
                "why": "'go slower than feels sensible, and tell someone you are doing it' — 慢一點、告訴別人（增加外部承諾）。",
            },
        ],
    },
]

# ---------------- Reading Part 4：插入句（整套抽） ----------------
R4_SETS = [
    {
        "id": "r4x02",
        "title": "Moving to a new city",
        "lead_en": "Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap.",
        "lead_zh": "文章中挖掉五句，從 A–H 選出最適合放進每個空格的一句（每句只能用一次）。",
        "passage": """I moved to Leeds for a job I was not sure I wanted. The flat I rented was chosen in twenty minutes, on a video call, from a different country. (1) ___ I had a sofa, a bed and a kettle, and no idea where anything was.

The first week was harder than I had expected. In my old city I knew which supermarket was open late and which bus went to the station without thinking. (2) ___ Every small decision took energy, and by Friday I was eating biscuits for dinner.

What changed things was a mistake. I got on the wrong bus and ended up outside a bakery on the other side of the city. The woman behind the counter asked if I was new, and then told me about a market on Saturdays. (3) ___ Not the market itself, which turned out to be mostly vegetables, but the fact that a stranger had bothered to tell me.

By the third month I had a routine: the same café on Sunday mornings, the same walk along the river after work. (4) ___ I still did not have many friends, but I had places where people recognised me, and that turned out to be enough to stop me feeling invisible.

Looking back, I would give one piece of advice to anyone doing the same thing. (5) ___ It feels like a waste of the first week, but it is the fastest way to stop being a visitor in your own life.""",
        "sentences": [
            {"k": "A", "txt": "It was the first useful thing that had happened to me there."},
            {"k": "B", "txt": "Here, even buying a loaf of bread required a decision."},
            {"k": "C", "txt": "Do not try to be efficient in the first month."},
            {"k": "D", "txt": "None of it was exciting, and that was exactly the point."},
            {"k": "E", "txt": "The furniture arrived before I did, which was the only thing that went to plan."},
            {"k": "F", "txt": "I had never used public transport before."},
            {"k": "G", "txt": "The job, in the end, lasted less than a year."},
            {"k": "H", "txt": "People in the north are famously friendly."},
        ],
        "answer": [4, 1, 0, 3, 2],
        "why": [
            "(1) 前一句說「在視訊裡二十分鐘就決定了房子」，後面說「有沙發、床、水壺，但不知道東西在哪」→ E（家具比我先到，唯一照計畫的）。",
            "(2) 前一句「在舊城市不用想就知道哪家超市開很晚」，後面「每個小決定都耗力氣」→ B（在這裡連買條麵包都要決定）。",
            "(3) 前一句是陌生人告訴我市集的事，後面「不是市集本身，而是有人願意告訴我」→ A（那是我在那裡遇到第一件有用的事）。",
            "(4) 前一句列出固定的咖啡店、固定的散步路線 → D（這些都不刺激，而重點正是如此）。",
            "(5) 後面說「感覺像浪費第一週，但這是最快不再覺得自己是訪客的方法」→ C（第一個月不要追求效率）。",
        ],
    },
    {
        "id": "r4x03",
        "title": "The night train",
        "lead_en": "Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap.",
        "lead_zh": "文章中挖掉五句，從 A–H 選出最適合放進每個空格的一句（每句只能用一次）。",
        "passage": """My father had always wanted to take the night train to Scotland, and at seventy-two he finally had a reason: his brother had moved to Inverness. (1) ___ I offered to drive him to the airport instead, which he refused.

We left London at nine in the evening. The carriage was almost empty, and the man who checked our tickets told us we were in the wrong coach. (2) ___ He was right, but the coach we were supposed to be in was full of a school group, so we stayed where we were and nobody minded.

Sleeping on a train is not like sleeping in a bed. (3) ___ I woke at four, looked out, and saw nothing at all — no lights, no houses, just a dark shape that might have been a hill. My father was already awake, sitting up with a cup of tea he had made himself in the little kitchen at the end of the coach.

At six the light came up and the view changed completely. (4) ___ My father said nothing for twenty minutes, which for him is a very long time. Then he said, 'Your mother would have liked this,' and I realised he had not been asleep at all.

We arrived at half past eight, three hours late because of a problem with the line near Perth. (5) ___ My uncle was waiting on the platform with a sign he had made himself, which said our names spelled wrongly.""",
        "sentences": [
            {"k": "A", "txt": "It was the first time he had mentioned her since the funeral."},
            {"k": "B", "txt": "The train, he said, was the only civilised way to travel."},
            {"k": "C", "txt": "Nobody seemed to think this was a problem."},
            {"k": "D", "txt": "You are aware of every stop, every door, every change in the sound of the wheels."},
            {"k": "E", "txt": "We were in coach F and should have been in coach C."},
            {"k": "F", "txt": "Mountains appeared, then a river, then a town with no road into it."},
            {"k": "G", "txt": "The tickets had cost more than flying."},
            {"k": "H", "txt": "He had not travelled by train for thirty years."},
        ],
        "answer": [1, 4, 3, 5, 2],
        "why": [
            "(1) 後面「我提議開車送他去機場，他拒絕了」→ B（他說火車是唯一文明的旅行方式），說明他堅持搭火車的理由。",
            "(2) 後面「他是對的，但那節車廂被學校團體佔滿，所以我們留在原位，沒人介意」→ E（我們在 F 車廂，應該在 C）。",
            "(3) 後面「我四點醒來，往外看什麼都沒有」→ D（你會察覺每一次停車、每一扇門、輪子聲音的變化）。",
            "(4) 前面「六點天亮，景色完全變了」→ F（山、河、沒有聯外道路的小鎮）。",
            "(5) 前一句說誤點三小時，後面說叔叔在月台等 → C（似乎沒有人覺得這是問題）。",
        ],
    },
    {
        "id": "r4x04",
        "title": "Learning to cook one thing well",
        "lead_en": "Five sentences have been removed from the text. Choose from sentences A\u2013H the one which fits each gap.",
        "lead_zh": "文章中挖掉五句，從 A\u2013H 選出最適合放進每個空格的一句（每句只能用一次）。",
        "passage": """For my first three years in my own flat I cooked the same six meals. They were not good, but they were fast, and speed was what I cared about. (1) ___ Then a friend stayed for a week and cooked for me every night, and I noticed something: she used fewer ingredients than I did, and it tasted better.

I asked her how. She said she had spent a year learning to make one dish properly \u2014 a simple tomato sauce \u2014 and that everything else had come from it. (2) ___ I had assumed the way to get better was to learn more recipes.

So I tried it. For six weeks I made the same sauce every Sunday. (3) ___ The first was too sharp, the second too sweet, and the third tasted of nothing at all. By the fifth week I had stopped following the recipe and started tasting as I went, which is not something a recipe can teach you.

The odd result was that I stopped being afraid of cooking for other people. (4) ___ When you know one thing well, you can tell whether it is working, and if it is not, you usually know why.

I am not a good cook now. I am a cook who is good at one sauce, and that has been enough to change how I eat. (5) ___ The answer is that the sauce is not the point; the point is having made something forty times and noticed what changed.""",
        "sentences": [
            {"k": "A", "txt": "That seemed almost like cheating."},
            {"k": "B", "txt": "I thought cooking was a talent you either had or did not."},
            {"k": "C", "txt": "People sometimes ask why I did not learn five dishes instead."},
            {"k": "D", "txt": "If it went wrong, I could order something."},
            {"k": "E", "txt": "Each attempt was slightly less wrong than the one before."},
            {"k": "F", "txt": "Before that, I had only ever cooked for myself."},
            {"k": "G", "txt": "A recipe, after all, hides the thing that matters."},
            {"k": "H", "txt": "My friend had trained as a chef for two years."},
        ],
        "answer": [1, 0, 4, 5, 2],
        "why": [
            "(1) 前一句說「快就好」，後面才出現轉折（朋友來煮）→ B（我以為做菜是天生才華，所以只求快、不覺得能學）。",
            "(2) 前面說朋友花一年只學好一道醬，後面說「我以為變強的方法是學更多食譜」→ A（那聽起來幾乎像作弊）。",
            "(3) 後面「第一次太酸、第二次太甜、第三次沒味道」→ E（每一次都比前一次錯得少一點）。",
            "(4) 前面「我不再怕煮給別人吃」→ F（在那之前我只煮給自己吃過）。",
            "(5) 後面「答案是醬不是重點」→ C（有人問我為什麼不學五道菜），一問一答。",
        ],
    },
]
