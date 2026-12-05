# -*- coding: utf-8 -*-
"""PET 聽力題庫（Part 1/2 可抽題，Part 3/4 整套抽）。"""

# ---------------- Listening Part 1：短對話 + 1 題（每組一個音檔） ----------------
L1_GROUPS = [
    {
        "id": "l1x08",
        "audio": "audio/l1x08.mp3",
        "script": [
            ["W", "A coffee, please. Actually no — it's so hot today. Do you have anything cold?"],
            ["M", "Orange juice, lemonade, or iced tea. The lemonade's fresh; I made it this morning."],
            ["W", "Is the orange juice fresh too?"],
            ["M", "It's from a bottle, I'm afraid. The iced tea's the one the students always buy."],
            ["W", "Does the lemonade have much sugar in it?"],
            ["M", "Not much — I only add a little. The iced tea's the sweet one."],
            ["W", "I'll have the lemonade, then. Large, please."],
            ["M", "Ice in it? It's already in the fridge."],
            ["W", "Yes, please. And no straw."],
        ],
        "q": "What does the woman order?",
        "o": ["A large coffee", "A large lemonade", "A small orange juice"],
        "a": 1,
        "why": "她一開口說咖啡，馬上改口要冷的；最後是 'the lemonade… Large' → 大杯檸檬水。陷阱是那句 'A coffee, please'。",
    },
    {
        "id": "l1x09",
        "audio": "audio/l1x09.mp3",
        "script": [
            ["M", "Excuse me, which bus goes to the museum?"],
            ["W", "The number 8 stops right outside. The 12 goes near it, but you'd have to walk back two streets."],
            ["M", "Two streets? Is it far?"],
            ["W", "Not far — about ten minutes, but it's uphill. There's a tram from the station as well."],
            ["M", "I've got a day ticket for buses. Does it cover the tram?"],
            ["W", "No, trams are separate. Buses only, I'm afraid."],
            ["M", "Right, I'll wait for the 8."],
            ["W", "It comes every twelve minutes. The next one's at quarter past."],
        ],
        "q": "Which bus should the man take?",
        "o": ["The number 8", "The number 12", "Either bus"],
        "a": 0,
        "why": "'The number 8 stops right outside' → 8 號直達門口。12 號要走兩條街（而且是上坡），所以不是『都可以』。",
    },
    {
        "id": "l1x10",
        "audio": "audio/l1x10.mp3",
        "script": [
            ["W", "We said half past seven, didn't we?"],
            ["M", "The film starts at eight, so let's meet at a quarter past seven instead — the queue's always long."],
            ["W", "Is it? Last time we walked straight in."],
            ["M", "That was a Tuesday. It's Friday today, and the new Bond film opened last night."],
            ["W", "Good point. Quarter past, then. Where — inside or outside?"],
            ["M", "Outside, by the ticket machines. If I'm late, get the tickets and wait for me."],
            ["W", "Fine. Outside the cinema, not inside."],
        ],
        "q": "What time will they meet?",
        "o": ["7.15", "7.30", "8.00"],
        "a": 0,
        "why": "'meet at a quarter past seven instead' → 7.15。7.30 是原本的時間（被改掉），8.00 是電影開演。",
    },
    {
        "id": "l1x11",
        "audio": "audio/l1x11.mp3",
        "script": [
            ["M", "I've lost my gloves somewhere. I had them on the bus."],
            ["W", "Was your wallet in the same bag?"],
            ["M", "No, that's here. Just the gloves — the blue ones."],
            ["W", "You had them when you came in. I saw you put something in your coat pocket."],
            ["M", "That was my phone. Oh — maybe the sports hall? I took them off to play."],
            ["W", "Ring them. They keep lost property for a month."],
            ["M", "They close at six. I'll call in the morning."],
        ],
        "q": "What has the man lost?",
        "o": ["His wallet", "His bag", "His gloves"],
        "a": 2,
        "why": "'Just the gloves' — 錢包還在、只有手套不見。bag 只是話題，沒丟。",
    },
    {
        "id": "l1x12",
        "audio": "audio/l1x12.mp3",
        "script": [
            ["W", "Will it be good for the picnic tomorrow?"],
            ["M", "The morning's fine, but rain comes in around four, so take the food early."],
            ["W", "Four? The forecast on my phone said sunny all day."],
            ["M", "That's for the coast. We're inland — the rain always reaches us first."],
            ["W", "Then we'll leave straight after breakfast. Can you bring the big blanket?"],
            ["M", "It's in the car already. Are the boys coming?"],
            ["W", "Yes, and Sam's bringing a ball."],
        ],
        "q": "What will the weather be like tomorrow?",
        "o": ["Rainy all day", "Fine until the afternoon", "Sunny all day"],
        "a": 1,
        "why": "'The morning's fine, but rain comes in around four' → 下午才下雨。all day sunny 是天氣預報講的，不是當地實際。",
    },
]

# ---------------- Listening Part 2：短獨白 + 1 題（加長版） ----------------
L2_GROUPS = [
    {
        "id": "l2x07",
        "audio": "audio/l2x07.mp3",
        "script": [
            ["W", "Hello, this is the Riverside Dental Centre. We're calling to confirm your appointment on Thursday at ten past four with Dr Patel. If you need to change it, please call before Wednesday, as Thursday morning is fully booked. Please arrive five minutes early and bring your insurance card. Our number is on your card."],
        ],
        "q": "Why is the woman calling?",
        "o": ["To cancel an appointment", "To confirm an appointment", "To make an appointment"],
        "a": 1,
        "why": "'calling to confirm your appointment' — 是確認。取消要打去改時間，這通不是。",
    },
    {
        "id": "l2x08",
        "audio": "audio/l2x08.mp3",
        "script": [
            ["M", "Good afternoon, customers. The shop will close in fifteen minutes, at half past five. Please take your shopping to the tills now, as the self-service machines are being repaired. Anything you don't want can be left at the desk by the door. The café on the first floor stays open until seven."],
        ],
        "q": "What is the shop announcing?",
        "o": ["That it is closing soon", "That the café is closed", "That the tills are broken"],
        "a": 0,
        "why": "'close in fifteen minutes, at half past five' → 快打烊。café 反而開到七點；自助結帳機在修，但人工櫃檯可以用。",
    },
    {
        "id": "l2x09",
        "audio": "audio/l2x09.mp3",
        "script": [
            ["W", "The tour begins at the gate at eleven. We climb the main tower first, then the gardens, and finish in the old kitchen. The stairs are narrow, so please wear comfortable shoes. Don't bring large bags — there's nowhere to leave them, as the cloakroom is being repaired. Cameras are fine, but no flash inside the tower."],
        ],
        "q": "What are visitors told not to bring?",
        "o": ["Cameras", "Large bags", "Children"],
        "a": 1,
        "why": "'Don't bring large bags' — 寄物處在維修，沒地方放。相機可以帶，只是不能用閃光。",
    },
    {
        "id": "l2x10",
        "audio": "audio/l2x10.mp3",
        "script": [
            ["M", "One more thing about the essay — I've put the deadline back to Friday because the computers were down on Monday. Same word count, same title. Email it to me, not to the office, and put your name in the file name. If you're stuck, come and see me on Tuesday afternoon; I'm not in on Wednesday."],
        ],
        "q": "What has changed?",
        "o": ["The word count", "The title", "The deadline"],
        "a": 2,
        "why": "'put the deadline back to Friday' → 期限延到週五。字數、題目、繳交方式（email 給老師）都沒變。",
    },
    {
        "id": "l2x11",
        "audio": "audio/l2x11.mp3",
        "script": [
            ["W", "The six o'clock yoga class is cancelled this week because the room is being painted. If you'd like, you can come to the seven-thirty class instead — there are still places, and it's the same teacher. Please book online so we know the numbers. Classes go back to normal next Monday."],
        ],
        "q": "What can students do?",
        "o": ["Join a later class", "Use a different room", "Get their money back"],
        "a": 0,
        "why": "六點的課取消，可改上七點半 → 更晚的課。教室在油漆，所以不是換教室；沒有提到退費。",
    },
    {
        "id": "l2x12",
        "audio": "audio/l2x12.mp3",
        "script": [
            ["M", "Traffic news at five o'clock. The coast road is closed in both directions after a lorry lost its load near the bridge. Drivers heading east should use the motorway — it will add about ten minutes. The bridge itself is open to pedestrians. We'll bring you another update at half past five."],
        ],
        "q": "What should drivers heading east do?",
        "o": ["Use the motorway", "Wait at the bridge", "Take the coast road"],
        "a": 0,
        "why": "'should use the motorway' — 海岸公路雙向封閉（貨車掉貨），東行改走高速公路，多十分鐘。",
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
