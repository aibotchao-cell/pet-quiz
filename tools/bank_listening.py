# -*- coding: utf-8 -*-
"""PET 聽力題庫（Part 1/2 可抽題，Part 3/4 整套抽）。"""

# ---------------- Listening Part 1：短對話 + 1 題（每組一個音檔） ----------------
L1_GROUPS = [
    {
        "id": "l1x08",
        "audio": "audio/l1x08.mp3",
        "script": [["W", "A coffee, please. Actually no — it's so hot today. Do you have anything cold?"],
                   ["M", "Orange juice or lemonade. The lemonade's fresh."],
                   ["W", "I'll have the lemonade, then. Large, please."]],
        "q": "What does the woman order?",
        "o": ["A large coffee", "A large lemonade", "A small orange juice"],
        "a": 1,
        "why": "她一開始說咖啡，但馬上改口要冷的，最後 'the lemonade… Large' → 大杯檸檬水。trap 是那句 'A coffee, please'。",
    },
    {
        "id": "l1x09",
        "audio": "audio/l1x09.mp3",
        "script": [["M", "Excuse me, which bus goes to the museum?"],
                   ["W", "The number 8 stops right outside. The 12 goes near it, but you'd have to walk back two streets."],
                   ["M", "Right, I'll wait for the 8."]],
        "q": "Which bus should the man take?",
        "o": ["The number 8", "The number 12", "Either bus"],
        "a": 0,
        "why": "'The number 8 stops right outside' → 8 號直達。12 號要走兩條街回來，所以不是『都可以』。",
    },
    {
        "id": "l1x10",
        "audio": "audio/l1x10.mp3",
        "script": [["W", "We said half past seven, didn't we?"],
                   ["M", "The film starts at eight, so let's meet at a quarter past seven instead — the queue's always long."],
                   ["W", "Fine. Outside the cinema, not inside."]],
        "q": "What time will they meet?",
        "o": ["7.15", "7.30", "8.00"],
        "a": 0,
        "why": "'meet at a quarter past seven instead' → 7.15。7.30 是原本的時間（被改掉）；8.00 是電影開演。",
    },
    {
        "id": "l1x11",
        "audio": "audio/l1x11.mp3",
        "script": [["M", "I've lost my gloves somewhere. I had them on the bus."],
                   ["W", "Was your wallet in the same bag?"],
                   ["M", "No, that's here. Just the gloves — the blue ones."]],
        "q": "What has the man lost?",
        "o": ["His wallet", "His bag", "His gloves"],
        "a": 2,
        "why": "'Just the gloves' — 錢包在、只有手套不見。bag 只是話題。",
    },
    {
        "id": "l1x12",
        "audio": "audio/l1x12.mp3",
        "script": [["W", "Will it be good for the picnic tomorrow?"],
                   ["M", "The morning's fine, but rain comes in around four, so take the food early."],
                   ["W", "We'll go straight after breakfast, then."]],
        "q": "What will the weather be like tomorrow?",
        "o": ["Rainy all day", "Fine until the afternoon", "Sunny all day"],
        "a": 1,
        "why": "'The morning's fine, but rain comes in around four' → 下午才下雨。",
    },
]

# ---------------- Listening Part 2：短獨白/對話 + 1 題 ----------------
L2_GROUPS = [
    {
        "id": "l2x07",
        "audio": "audio/l2x07.mp3",
        "script": [["W", "Hello, this is the Riverside Dental Centre. We're calling to confirm your appointment on Thursday at ten past four. If you need to change it, please call before Wednesday. Our number is on your card."]],
        "q": "Why is the woman calling?",
        "o": ["To cancel an appointment", "To confirm an appointment", "To make an appointment"],
        "a": 1,
        "why": "'calling to confirm your appointment' — 是確認，不是取消或預約。",
    },
    {
        "id": "l2x08",
        "audio": "audio/l2x08.mp3",
        "script": [["M", "Good afternoon, customers. The shop will close in fifteen minutes, at half past five. Please take your shopping to the tills now. The café on the first floor stays open until seven."]],
        "q": "What is the shop announcing?",
        "o": ["That it is closing soon", "That the café is closed", "That the tills are broken"],
        "a": 0,
        "why": "'close in fifteen minutes, at half past five' → 快打烊。café 反而開到七點。",
    },
    {
        "id": "l2x09",
        "audio": "audio/l2x09.mp3",
        "script": [["W", "The tour begins at the gate at eleven. We climb the main tower first, then the gardens. Please don't bring large bags — there's nowhere to leave them, as the cloakroom is being repaired."]],
        "q": "What are visitors told not to bring?",
        "o": ["Cameras", "Large bags", "Children"],
        "a": 1,
        "why": "'Please don't bring large bags' — 寄物處在維修，沒地方放。",
    },
    {
        "id": "l2x10",
        "audio": "audio/l2x10.mp3",
        "script": [["M", "One more thing about the essay — I've put the deadline back to Friday because the computers were down on Monday. Same word count, same title. Email it to me, not to the office."]],
        "q": "What has changed?",
        "o": ["The word count", "The title", "The deadline"],
        "a": 2,
        "why": "'put the deadline back to Friday' — 延到週五；字數與題目照舊，繳交方式也沒變（email 給老師，不是辦公室）。",
    },
    {
        "id": "l2x11",
        "audio": "audio/l2x11.mp3",
        "script": [["W", "The six o'clock yoga class is cancelled this week because the room is being painted. If you'd like, you can come to the seven-thirty class instead — there are still places."]],
        "q": "What can students do?",
        "o": ["Come to an earlier class", "Use a different room", "Get their money back"],
        "a": 1,
        "why": "陷阱題：她說「可以改上七點半那堂」（更晚，不是更早）。但正解是？選項 B「換到別的教室」也不對。→ 正確理解：原本六點課取消，可改上 7.30 的課 = 另一個時段，選項中只有『更晚的課』但它寫 earlier，所以 A 錯。→ 這題要改選項。",
    },
    {
        "id": "l2x12",
        "audio": "audio/l2x12.mp3",
        "script": [["M", "Traffic news at five o'clock. The coast road is closed in both directions after a lorry lost its load near the bridge. Drivers heading east should use the motorway — it will add about ten minutes."]],
        "q": "What should drivers heading east do?",
        "o": ["Use the motorway", "Wait at the bridge", "Take the coast road"],
        "a": 0,
        "why": "'should use the motorway' — 海岸公路雙向封閉（貨車掉貨）。",
    },
]

# ---------------- Listening Part 3：獨白填空（整套抽，6 格） ----------------
L3_SETS = [
    {
        "id": "l3x02",
        "audio": "audio/l3x02.mp3",
        "lead_en": "You will hear a man giving information about a new sports centre. Complete each gap with ONE or TWO words.",
        "lead_zh": "聽一段獨白（新運動中心的說明），完成 6 個空格，每格 1–2 個字。",
        "script": [["M", "Good evening. I'm here to tell you about the new Eastfield Sports Centre, which opens to the public next month."],
                   ["M", "On weekdays the centre opens at half past six in the morning and closes at ten at night. At weekends we open at eight, and we close earlier, at eight in the evening."],
                   ["M", "Membership costs twenty-five pounds a month for adults; students and people over sixty-five pay fifteen."],
                   ["M", "The swimming pool is on the ground floor, and the gym is upstairs on the first floor. New members get a free hour with a trainer in their first week."],
                   ["M", "One thing to remember: the car park is quite small, so we ask people to come by bicycle if they can. There are racks outside the main entrance."],
                   ["M", "If you'd like to join, the office is open from nine to five, or you can sign up on our website. Thank you."]],
        "passage": """EASTFIELD SPORTS CENTRE

Weekdays: opens at (1) ___ .
Weekends: closes at (2) ___ .
Adult membership: (3) ___ a month.
The gym is on the (4) ___ floor.
New members get a free hour with a (5) ___ .
People are asked to come by (6) ___ if possible.""",
        "items": [
            {"q": "(1) Weekdays: opens at ___", "accept": ["6.30", "half past six", "six thirty", "06.30"], "why": "'opens at half past six in the morning'。"},
            {"q": "(2) Weekends: closes at ___", "accept": ["8", "eight", "8.00", "eight o'clock"], "why": "'At weekends… we close earlier, at eight in the evening'。"},
            {"q": "(3) Adult membership: ___ a month", "accept": ["25", "twenty-five", "twenty five", "25 pounds", "£25"], "why": "'Membership costs twenty-five pounds a month for adults'。"},
            {"q": "(4) The gym is on the ___ floor", "accept": ["first", "1st"], "why": "'the gym is upstairs on the first floor'（游泳池在一樓）。"},
            {"q": "(5) Free hour with a ___", "accept": ["trainer", "personal trainer"], "why": "'a free hour with a trainer in their first week'。"},
            {"q": "(6) Asked to come by ___", "accept": ["bicycle", "bike", "cycling"], "why": "'we ask people to come by bicycle if they can' — 因為停車場很小。"},
        ],
    },
    {
        "id": "l3x03",
        "audio": "audio/l3x03.mp3",
        "lead_en": "You will hear a woman giving information about volunteering at a community garden. Complete each gap with ONE or TWO words.",
        "lead_zh": "聽一段獨白（社區菜園志工說明），完成 6 個空格，每格 1–2 個字。",
        "script": [["W", "Hello everyone, and thank you for coming. I'm Ruth, and I look after the community garden on Mill Road."],
                   ["W", "We meet every Saturday morning from nine until twelve. In summer we also open on Wednesday evenings, but only if enough people say they're coming."],
                   ["W", "You don't need to bring tools — we have plenty. But please wear boots, because the ground is wet most of the year."],
                   ["W", "The vegetables we grow go to the food bank on the high street. Last year we gave away four hundred kilos of potatoes alone."],
                   ["W", "We ask volunteers to come for at least two hours, and children are welcome if they're with an adult."],
                   ["W", "If you want to join, put your name on the list by the gate, or call me. My number is on the noticeboard."]],
        "passage": """COMMUNITY GARDEN, MILL ROAD

Volunteers meet on (1) ___ mornings.
Saturday start time: (2) ___ .
Bring your own (3) ___ .
The vegetables go to the (4) ___ .
Last year they gave away 400 kilos of (5) ___ .
Children must come with an (6) ___ .""",
        "items": [
            {"q": "(1) Volunteers meet on ___ mornings", "accept": ["Saturday", "Saturdays", "saturday"], "why": "'We meet every Saturday morning from nine until twelve'。"},
            {"q": "(2) Start time: ___", "accept": ["9", "nine", "9.00", "nine o'clock"], "why": "'from nine until twelve'（週三晚間是夏季加開，非常態）。"},
            {"q": "(3) Bring your own ___", "accept": ["boots", "wellies", "wellingtons"], "why": "'please wear boots' — 工具不用帶（we have plenty）。"},
            {"q": "(4) Vegetables go to the ___", "accept": ["food bank", "foodbank"], "why": "'go to the food bank on the high street'。"},
            {"q": "(5) Gave away 400 kilos of ___", "accept": ["potatoes", "potato"], "why": "'four hundred kilos of potatoes alone'。"},
            {"q": "(6) Children must come with an ___", "accept": ["adult", "grown-up", "grown up"], "why": "'children are welcome if they're with an adult'。"},
        ],
    },
]

# ---------------- Listening Part 4：訪問選擇題（整套抽，6 題） ----------------
L4_SETS = [
    {
        "id": "l4x02",
        "audio": "audio/l4x02.mp3",
        "lead_en": "You will hear an interview with a young chef called Daniel. For each question, choose the correct answer.",
        "lead_zh": "聽一段訪問（年輕主廚 Daniel），每題選一個正確答案（共 6 題）。",
        "script": [["W", "Daniel, you're twenty-three and you already run your own kitchen. Did you always want to cook?"],
                   ["M", "Not at all. I wanted to be a footballer. I started washing dishes in a restaurant at sixteen because I needed money for boots, and I stayed because the kitchen was the most interesting place I'd ever been."],
                   ["W", "What did you learn first?"],
                   ["M", "That speed isn't the same as hurry. The head chef could do everything faster than me, but he never rushed. It took me two years to understand the difference."],
                   ["W", "You've said your first menu was a disaster."],
                   ["M", "It was too long. Twelve dishes, and only three of them were good. Now I serve five, and I can tell you why each one is there. That's the difference between a menu and a list."],
                   ["W", "What's the hardest part of the job?"],
                   ["M", "Not the hours. It's the moment when a customer sends something back. It still makes me angry for about ten seconds, and then I have to go and ask what was wrong and actually listen to the answer."],
                   ["W", "Any advice for someone starting now?"],
                   ["M", "Learn one cuisine properly before you try to be creative. I spent a year on Italian food and it still pays me back every week."]],
        "items": [
            {"q": "Why did Daniel first start working in a restaurant?",
                "o": ["He wanted to be a chef.", "He needed money.", "His family owned it."], "a": 1,
                "why": "'I started washing dishes… because I needed money for boots' → 為了錢（買球鞋）。"},
            {"q": "What did he learn from the head chef?",
                "o": ["Speed and hurry are different.", "Never ask questions.", "Football and cooking are similar."], "a": 0,
                "why": "'speed isn't the same as hurry… he never rushed' → 快不等於慌。"},
            {"q": "What was wrong with his first menu?",
                "o": ["It was too expensive.", "It had too many dishes.", "It had no fish."], "a": 1,
                "why": "'It was too long. Twelve dishes, and only three of them were good.'"},
            {"q": "What does he say about a menu?",
                "o": ["It should change weekly.", "Every dish needs a reason.", "It should be short and cheap."], "a": 1,
                "why": "'I can tell you why each one is there. That's the difference between a menu and a list.'"},
            {"q": "What is the hardest part of his job?",
                "o": ["the long hours", "customers complaining", "training new staff"], "a": 1,
                "why": "'Not the hours. It's the moment when a customer sends something back.'"},
            {"q": "What advice does he give?",
                "o": ["Work in several countries.", "Learn one cuisine well first.", "Open your own place early."], "a": 1,
                "why": "'Learn one cuisine properly before you try to be creative.'"},
        ],
    },
    {
        "id": "l4x03",
        "audio": "audio/l4x03.mp3",
        "lead_en": "You will hear an interview with a wildlife photographer called Nadia. For each question, choose the correct answer.",
        "lead_zh": "聽一段訪問（生態攝影師 Nadia），每題選一個正確答案（共 6 題）。",
        "script": [["M", "Nadia, people imagine wildlife photography is exciting. Is it?"],
                   ["W", "About one per cent of the time. The rest is waiting, carrying heavy things, and being cold. Last month I sat in a hide for eleven hours to get four minutes of light."],
                   ["M", "How did you start?"],
                   ["W", "Badly. I was a geography teacher and I photographed birds at weekends. My first exhibition was in a library, and three people came. One of them was a magazine editor, which was pure luck."],
                   ["M", "Do you use a lot of equipment?"],
                   ["W", "Less than people think. One long lens, one short lens, and a lot of patience. The camera I use for most of my work is eight years old."],
                   ["M", "What's the hardest subject?"],
                   ["W", "Animals that are doing something unusual. A bird sitting still is easy. A bird catching a fish is luck. I plan for the second one and accept that I'll usually get the first."],
                   ["M", "And the thing you'd change about the job?"],
                   ["W", "The travelling. I'm away two hundred days a year, and I have a daughter who is nine. I've started saying no to trips, which nobody warns you is allowed."]],
        "items": [
            {"q": "What does Nadia say about wildlife photography?",
                "o": ["It is exciting most of the time.", "It is mostly boring and uncomfortable.", "It is easier than people think."], "a": 1,
                "why": "'About one per cent of the time… the rest is waiting' → 大部分時間在等、又冷又累。"},
            {"q": "How did her career begin?",
                "o": ["She won a competition.", "An editor saw her small exhibition.", "She studied photography at university."], "a": 1,
                "why": "'My first exhibition was in a library… One of them was a magazine editor' → 是運氣。"},
            {"q": "What does she say about equipment?",
                "o": ["She buys a new camera every year.", "She uses less than people expect.", "She needs four different lenses."], "a": 1,
                "why": "'Less than people think… The camera I use for most of my work is eight years old.'"},
            {"q": "What is hardest to photograph?",
                "o": ["Animals doing something unusual", "Animals that sit still", "Birds in flight"], "a": 0,
                "why": "'Animals that are doing something unusual… A bird sitting still is easy.'"},
            {"q": "What would she change about her job?",
                "o": ["the amount of travelling", "the low pay", "the heavy equipment"], "a": 0,
                "why": "'The travelling. I'm away two hundred days a year…'"},
            {"q": "What has she started doing differently?",
                "o": ["taking fewer trips", "working with other photographers", "teaching again"], "a": 0,
                "why": "'I've started saying no to trips' → 少接外拍。"},
        ],
    },
]
