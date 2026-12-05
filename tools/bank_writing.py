# -*- coding: utf-8 -*-
"""PET Writing 題庫（B1 Preliminary 2020 格式）— 依官方題本排版。

Part 1：一定要寫。讀一封朋友 email ＋ 左邊的筆記，回信用到「全部」筆記，約 100 字。
Part 2：兩題選一題（Q2 文章 article / Q3 故事 story），約 100 字。
"""

EMAIL_TASKS = [
    {
        "id": "w1e1", "friend": "Alex", "subject": "Running",
        "body": [
            "Hey,",
            "I'm glad you can come to my house to go running with me and my older sister next weekend.",
            "There's a big park near my house and we usually go there to run for about 5 km. Is 5 km a good distance for you?",
            "My sister and I had planned to pick you up, but her car broke down yesterday. I hope it won't be a problem for you to get to my house.",
            "We'll probably get hungry. My mum wants to know what food she can make for us to eat. Any ideas?",
            "See you soon,",
            "Alex",
        ],
        "notes": [
            {"p": 1, "text": "Me too!"},
            {"p": 2, "text": "Tell Alex"},
            {"p": 3, "text": "Don't worry because \u2026"},
            {"p": 4, "text": "Suggest \u2026"},
        ],
        "sample": (
            "Hi Alex,\n\n"
            "Thanks for your email. Me too \u2014 I'm really looking forward to running with you and your sister!\n\n"
            "Five kilometres is fine for me. I usually run about that far with my dad, so I think I can do it.\n\n"
            "Don't worry about the car. I can take the bus to your house \u2014 it only takes twenty minutes, and the stop is near your road.\n\n"
            "For food, sandwiches and some fruit would be great. Maybe your mum could make her chocolate cake too?\n\n"
            "See you next weekend,\nEdward"
        ),
        "checklist": [
            "開頭打招呼、結尾道別（Hi Alex, / See you, Edward）",
            "四個筆記全部用到，而且每個都寫了至少一句",
            "有回答問題（Is 5 km OK?）不是只寫 I agree",
            "字數 90\u2013110 字",
            "過去式、未來式各出現一次（was / will / can）",
        ],
    },
    {
        "id": "w1e2", "friend": "Pat", "subject": "School music project",
        "body": [
            "Hi,",
            "I've been to the library and got a couple of books we can use to help us with the school music project we're doing together.",
            "I think we should write about classical music \u2013 what do you think?",
            "Shall we use your laptop to work on the project?",
            "It's probably a good idea to get someone to check our work before we give it to the teacher. Who's the best person to ask?",
            "See you soon,",
            "Pat",
        ],
        "notes": [
            {"p": 1, "text": "Thanks!"},
            {"p": 2, "text": "Tell Pat"},
            {"p": 3, "text": "Sorry, but \u2026"},
            {"p": 4, "text": "Suggest someone"},
        ],
        "sample": (
            "Hi Pat,\n\n"
            "Thanks for going to the library \u2014 that's really helpful. Those books will save us a lot of time.\n\n"
            "I agree about classical music. We could write about Vivaldi because everyone knows his music, and it's easy to find recordings.\n\n"
            "Sorry, but my laptop is broken at the moment. My brother's computer is free in the afternoon, though, so we can use that.\n\n"
            "Why don't we ask Mr Chen? He teaches music and he's always happy to help.\n\n"
            "See you at school,\nEdward"
        ),
        "checklist": [
            "四個筆記都有回應（Thanks / 回覆意見 / 拒絕+替代方案 / 建議人選）",
            "拒絕時有給理由和替代方案（Sorry, but \u2026 instead）",
            "有意見句（I think / I agree / Why don't we \u2026）",
            "字數 90\u2013110 字",
        ],
    },
    {
        "id": "w1e3", "friend": "Jo", "subject": "Bike ride on Sunday",
        "body": [
            "Hello,",
            "My family are going on a bike ride in the countryside on Sunday and I'd love you to come with us.",
            "We're planning to leave at about nine in the morning and be back before dinner. Is that too early for you?",
            "You can borrow my sister's bike if yours is still broken \u2013 she isn't coming with us.",
            "We're going to stop for lunch near the river. What would you like to bring?",
            "Write back soon,",
            "Jo",
        ],
        "notes": [
            {"p": 1, "text": "Say yes!"},
            {"p": 2, "text": "Tell Jo"},
            {"p": 3, "text": "Thanks, but \u2026"},
            {"p": 4, "text": "Suggest \u2026"},
        ],
        "sample": (
            "Hi Jo,\n\n"
            "Yes please \u2014 I'd love to come on the bike ride with your family!\n\n"
            "Nine o'clock is fine for me. I'm usually awake at seven, so I'll be ready.\n\n"
            "Thanks for offering your sister's bike, but I've just had mine repaired, so I'll bring my own.\n\n"
            "For lunch I'll bring some sandwiches and a big bottle of water. Maybe we could also buy ice cream near the river?\n\n"
            "See you on Sunday,\nEdward"
        ),
        "checklist": [
            "四個筆記全部回應",
            "接受邀請有寫得自然（Yes please / I'd love to）",
            "borrow 的提議要有回應（接受或婉謝＋理由）",
            "字數 90\u2013110 字",
        ],
    },
    {
        "id": "w1e4", "friend": "Chris", "subject": "Our English project",
        "body": [
            "Hi,",
            "Thanks for sending me your part of the English project. I've read it and I think it's really good.",
            "I'm worried about the poster, though. We only have three days left and we haven't started it. What should we do?",
            "Could you come to my house on Wednesday afternoon so we can finish it together?",
            "My mum says she can take us to school on Friday morning with the poster. Is that OK with you?",
            "Best wishes,",
            "Chris",
        ],
        "notes": [
            {"p": 1, "text": "You're welcome!"},
            {"p": 2, "text": "Suggest \u2026"},
            {"p": 3, "text": "Sorry, but \u2026"},
            {"p": 4, "text": "Say yes"},
        ],
        "sample": (
            "Hi Chris,\n\n"
            "You're welcome \u2014 I'm glad you liked it. Your ideas were good too!\n\n"
            "Don't worry about the poster. Why don't we work on it in the school library at lunchtime? It's quieter there.\n\n"
            "Sorry, but I can't come on Wednesday afternoon because I have football practice. Could we meet on Thursday instead?\n\n"
            "Friday morning is perfect. Please thank your mum for me.\n\n"
            "Best wishes,\nEdward"
        ),
        "checklist": [
            "每個筆記都有回應，且不是同一個句型重複",
            "道歉/婉拒有理由＋替代時間",
            "最後一個筆記是「答應」，要明確講 OK",
            "字數 90\u2013110 字",
        ],
    },
]

PART2_SETS = [
    {
        "id": "w2a",
        "article": {
            "q": "Question 2",
            "where": "You see this announcement on an English-language website for young people.",
            "head": "Articles wanted!",
            "title": "Learning outside school",
            "lines": ["What kinds of things can young people learn when they're not at school?",
                      "How can these things help young people when they're at school?",
                      "The best article answering these questions will win a prize!"],
            "prompt": "Write your article.",
            "sample": (
                "Learning outside school\n\n"
                "We learn a lot of important things when we aren't at school. For example, I play football "
                "three times a week, and my coach teaches us how to work in a team. I also help my mum in "
                "the kitchen, so now I can cook simple meals.\n\n"
                "These things help me at school, too. Teamwork makes group projects much easier, and cooking "
                "teaches you to follow instructions carefully \u2014 just like in science lessons. Also, when I "
                "spend time outside, I feel less tired, so I can concentrate better in class.\n\n"
                "In my opinion, schools should ask students about what they learn outside, because it's "
                "often as useful as homework!"
            ),
        },
        "story": {
            "q": "Question 3",
            "where": "Your English teacher has asked you to write a story.",
            "first": "I came out of the shop and I saw my friends walking towards me.",
            "prompt": "Write your story.",
            "sample": (
                "I came out of the shop and I saw my friends walking towards me. They were carrying a "
                "basketball and laughing, so I ran to meet them.\n\n"
                "\u201cWe're going to the park \u2014 come with us!\u201d said Ken. I looked at my watch. It was "
                "already five o'clock and my mum was waiting for the shopping.\n\n"
                "I called her and she laughed. \u201cOK, one hour, but don't be late for dinner.\u201d\n\n"
                "We played until the sun went down. I got home at seven, tired and hungry, with the "
                "shopping \u2014 and a big smile on my face."
            ),
        },
        "checklist": [
            "Part 2 只寫「一題」（Q2 或 Q3），不要兩題都寫",
            "article 要有標題、分 2\u20133 段、回答公告裡的全部問題",
            "story 第一句必須一模一樣照抄，之後用過去式",
            "字數 90\u2013110 字；至少用 3 個連接詞（because / so / but / also / when）",
        ],
    },
    {
        "id": "w2b",
        "article": {
            "q": "Question 2",
            "where": "You see this announcement in an English-language magazine for young people.",
            "head": "Articles wanted!",
            "title": "Free time",
            "lines": ["When you and your friends are not at school, do you prefer just relaxing at home, or doing organised activities such as going to a club or having sports lessons? Why?",
                      "We'll publish the ten best articles answering these questions next month!"],
            "prompt": "Write your article.",
            "sample": (
                "Free time\n\n"
                "In my free time I prefer doing organised activities, like football practice and my "
                "chess club. I know that relaxing at home is nice, but I get bored if I stay inside all day.\n\n"
                "When I have a club, I meet my friends and we learn something new together. Last month our "
                "chess club had a competition, and although I didn't win, I really enjoyed it. Sport also "
                "helps me sleep better and feel less stressed about school.\n\n"
                "Of course, sometimes I just want to watch a film at home. But if I had to choose, I'd "
                "choose the club every time."
            ),
        },
        "story": {
            "q": "Question 3",
            "where": "Your English teacher has asked you to write a story.",
            "first": "Mallory opened the door and ran down the street.",
            "prompt": "Write your story.",
            "sample": (
                "Mallory opened the door and ran down the street. She had never been so late in her life.\n\n"
                "The bus was already at the corner, and the driver was closing the doors. She waved and "
                "shouted, but he didn't see her.\n\n"
                "Then a man on a bike stopped next to her. \u201cNeed a lift?\u201d he asked. Mallory looked at "
                "his old red bike and then at her watch. \u201cYes, please!\u201d\n\n"
                "They arrived at the school just in time. Her teacher smiled. \u201cYou're lucky, Mallory.\u201d "
                "She definitely was."
            ),
        },
        "checklist": [
            "Part 2 只寫「一題」",
            "article 有標題、分段、回答兩個問題（偏好什麼＋為什麼）",
            "story 第一句照抄，全篇過去式，有 beginning\u2013middle\u2013end",
            "字數 90\u2013110 字",
        ],
    },
    {
        "id": "w2c",
        "article": {
            "q": "Question 2",
            "where": "You see this announcement on your school website.",
            "head": "Articles wanted!",
            "title": "A new club at school",
            "lines": ["What new club would you like your school to start?",
                      "Why would students enjoy it?",
                      "The best three articles will appear in the school magazine."],
            "prompt": "Write your article.",
            "sample": (
                "A new club at school\n\n"
                "If I could start one new club at my school, it would be a photography club. A lot of my "
                "friends take photos with their phones, but nobody teaches them how to do it well.\n\n"
                "Students would enjoy it because we could go outside in the afternoon and take pictures of "
                "the park and the market near school. We could also have a competition every month, and the "
                "best photos could go on the school website.\n\n"
                "I think it would be popular, and it isn't expensive \u2014 we only need a teacher and some "
                "free time. I hope the school will think about it!"
            ),
        },
        "story": {
            "q": "Question 3",
            "where": "Your English teacher has asked you to write a story.",
            "first": "It was the quietest day of the year.",
            "prompt": "Write your story.",
            "sample": (
                "It was the quietest day of the year. There were no cars in the street, no dogs barking, "
                "and the school was completely empty.\n\n"
                "Tom was there alone because he had left his homework in his desk. He walked along the "
                "corridor and listened. Nothing.\n\n"
                "Then he heard a small sound. It came from the music room. He opened the door slowly and "
                "saw an old radio playing by itself.\n\n"
                "Tom laughed, took his homework and switched it off. Outside, the first bus of the morning "
                "went past, and the town woke up again."
            ),
        },
        "checklist": [
            "Part 2 只寫「一題」",
            "article 有標題＋兩個問題都回答到",
            "story 第一句照抄，用過去式，最後有收尾",
            "字數 90\u2013110 字",
        ],
    },
    {
        "id": "w2d",
        "article": {
            "q": "Question 2",
            "where": "You see this announcement in an English-language magazine for young people.",
            "head": "Articles wanted!",
            "title": "My favourite place",
            "lines": ["Where is your favourite place?",
                      "Why do you like going there?",
                      "What do you usually do there?"],
            "prompt": "Write your article.",
            "sample": (
                "My favourite place\n\n"
                "My favourite place is a small bookshop near my grandparents' house. It's old, it smells of "
                "paper, and the woman who works there always remembers my name.\n\n"
                "I like going there because it's very quiet. There are no video games and no homework, "
                "just hundreds of books. I can sit on the floor and read for an hour and nobody says "
                "\u201churry up\u201d.\n\n"
                "I usually look for adventure stories, and sometimes I buy a comic with my pocket money. "
                "If you ever visit my town, I'll show you the shop!"
            ),
        },
        "story": {
            "q": "Question 3",
            "where": "Your English teacher has asked you to write a story.",
            "first": "As soon as the lights went out, we heard a noise.",
            "prompt": "Write your story.",
            "sample": (
                "As soon as the lights went out, we heard a noise. It came from the kitchen, and my little "
                "sister screamed.\n\n"
                "Our parents were out, so I took a torch and walked slowly towards the door. The noise "
                "stopped. Then it started again \u2014 a soft banging sound.\n\n"
                "I opened the door and laughed. The cat was sitting on the table with a plate on its head.\n\n"
                "We lit some candles and waited for our parents. When they came home, they didn't believe "
                "our story, but the cat did look very guilty."
            ),
        },
        "checklist": [
            "Part 2 只寫「一題」",
            "article 三個問題都有回答（where / why / what）",
            "story 第一句照抄、過去式、有一個 surprise 或轉折",
            "字數 90\u2013110 字",
        ],
    },
]

WRITING = {"email": EMAIL_TASKS, "p2": PART2_SETS}
