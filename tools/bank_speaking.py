# -*- coding: utf-8 -*-
"""PET Speaking 題庫（B1 Preliminary，2020 格式）。

真考是兩人一組、四位（兩兩）考官面對面 10-12 分鐘；這裡做成「打字版」：
小孩用文字寫下他會怎麼說，系統用 B1 rubric 估「有沒有達到 PET 標準」。

四個 Parts：
  Part 1  個人問答（約 2 分鐘）
  Part 2  描述照片（每人約 1 分鐘）
  Part 3  兩人討論（約 2 分鐘）— 單人練習時寫「你會怎麼說」
  Part 4  延伸問答（約 3 分鐘）
"""

P1_SETS = [
    {"id": "s1a", "items": [
        {"q": "What's your name?", "min": 6,
         "model": "My name's Edward. I'm eleven years old and I live in Taipei."},
        {"q": "Where do you live?", "min": 10,
         "model": "I live in Linkou, a town near Taipei. It's quiet, and there's a big park near my home."},
        {"q": "Tell me about your family.", "min": 20,
         "model": "There are four people in my family: my mum, my dad, my older brother and me. My brother is twelve and we play football together at the weekend."},
        {"q": "What do you usually do at the weekend?", "min": 20,
         "model": "On Saturday morning I have football practice. In the afternoon I do my homework, and in the evening we usually watch a film together."},
        {"q": "Which subject do you enjoy most at school? Why?", "min": 20,
         "model": "I enjoy science most because we do experiments, and our teacher explains things clearly. It's never boring."},
        {"q": "Do you prefer playing sport or watching it? Why?", "min": 20,
         "model": "I prefer playing sport because I like being in a team. Watching is fun too, but it's more exciting when you're on the pitch."},
    ]},
    {"id": "s1b", "items": [
        {"q": "How old are you?", "min": 6,
         "model": "I'm ten, and my birthday is in March."},
        {"q": "What do you do in your free time?", "min": 15,
         "model": "In my free time I play basketball with my friends and I read comics. I also like drawing."},
        {"q": "Tell me about your best friend.", "min": 20,
         "model": "My best friend is called Ken. We're in the same class. He's funny and he's really good at maths, so he helps me with my homework."},
        {"q": "What did you do last weekend?", "min": 20,
         "model": "Last weekend I went to my grandparents' house. We had lunch together and then I played chess with my grandad. I lost twice!"},
        {"q": "Do you like travelling? Why?", "min": 15,
         "model": "Yes, I love travelling because I can try new food and see different places. Last summer we went to Japan."},
        {"q": "What would you like to do when you leave school?", "min": 15,
         "model": "I'd like to be an engineer because I enjoy building things. Maybe I'll study in another country."},
    ]},
]

P2_SETS = [
    {"id": "s2a", "scene": "picnic",
     "hint": "Say what you can see: who the people are, what they are doing, where they are, and how they feel."},
    {"id": "s2b", "scene": "classroom",
     "hint": "Say what you can see: who the people are, what they are doing, where they are, and how they feel."},
    {"id": "s2c", "scene": "market",
     "hint": "Say what you can see: who the people are, what they are doing, where they are, and how they feel."},
    {"id": "s2d", "scene": "football",
     "hint": "Say what you can see: who the people are, what they are doing, where they are, and how they feel."},
]

P3_SETS = [
    {"id": "s3a", "title": "A class trip",
     "task": "Your class is choosing where to go for a school trip. Talk together about the three ideas and say which one is best.",
     "ideas": ["visit a science museum", "spend a day at the beach", "go to a theme park"],
     "model": "I think the science museum is the best idea, because we can learn something new and it's cheaper than a theme park. What do you think? \u2026 Yes, the beach is fun too, but it might rain. Shall we choose the museum?"},
    {"id": "s3b", "title": "Keeping fit",
     "task": "Your class is making a poster about keeping fit. Talk together about these activities and say which one is best for young people.",
     "ideas": ["swimming", "cycling to school", "dancing", "playing ball games"],
     "model": "In my opinion cycling to school is the best one, because you can do it every day and it's free. Swimming is good for your whole body, though. Which one would you choose?"},
    {"id": "s3c", "title": "A present for a friend",
     "task": "Your friend is moving to another city. Talk together about the best present to buy, and say why.",
     "ideas": ["a photo book of your class", "a pair of headphones", "a football", "a new game"],
     "model": "I'd buy a photo book, because he can look at it and remember us. A game is nice, but he's got lots already. What about you \u2014 what would you choose?"},
]

P4_SETS = [
    {"id": "s4a", "topic": "trips & free time", "items": [
        {"q": "Do you enjoy going on school trips? Why?", "model": "Yes, I do, because we don't have lessons and I can talk to my friends all day."},
        {"q": "What do you usually take with you when you go on a trip?", "model": "I usually take some water, a snack and my phone, but we aren't allowed to use phones on the bus."},
        {"q": "Is it better to travel by bus or by train? Why?", "model": "I think the train is better because it's faster and you can walk around."},
        {"q": "Where would you like to go with your class next year?", "model": "I'd like to go to the mountains, because I've never been camping before."},
    ]},
    {"id": "s4b", "topic": "sport & health", "items": [
        {"q": "How often do you do sport?", "model": "I play football twice a week and I sometimes go swimming at the weekend."},
        {"q": "Why do some young people not like sport?", "model": "Maybe because they think it's tiring, or they're worried about making mistakes in front of others."},
        {"q": "Is it important for schools to have sports lessons? Why?", "model": "Yes, I think it is, because not everyone can do sport outside school, and it's good for your health."},
        {"q": "What new sport would you like to try?", "model": "I'd like to try climbing, because it looks exciting and you have to think a lot."},
    ]},
]

SPEAKING = {"p1": P1_SETS, "p2": P2_SETS, "p3": P3_SETS, "p4": P4_SETS}
