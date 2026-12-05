# -*- coding: utf-8 -*-
"""B1 單字題庫（依 Cambridge B1 Preliminary Appendix 2 主題字表挑選，偏難字優先）

每筆：(主題, 詞性, 難度, 英文, 中文可接受答案（用、分隔）, 例句（用 ____ 挖空）)
難度 d=3 較難、2 中等。抽題時 d=3 優先。
"""

VOCAB_RAW = [
    # ---------- Clothes and Accessories ----------
    ("Clothes", "n", 3, "dressing gown", "睡袍、浴袍", "She put on her ____ and went downstairs for breakfast."),
    ("Clothes", "n", 3, "rucksack", "背包、後背包", "He carried his books in a heavy ____ on his back."),
    ("Clothes", "n", 3, "sleeve", "袖子", "The ____ of my shirt is too long."),
    ("Clothes", "n", 3, "collar", "衣領、領子", "He turned up his ____ because it was cold."),
    ("Clothes", "adj", 3, "waterproof", "防水的", "You need a ____ jacket for walking in the rain."),
    ("Clothes", "n", 2, "scarf", "圍巾、頭巾", "She wore a red ____ around her neck."),
    ("Clothes", "n", 2, "jumper", "毛衣、針織衫", "I need a warm ____ for the winter."),
    ("Clothes", "n", 2, "sandals", "涼鞋", "In summer I wear ____ instead of shoes."),
    ("Clothes", "n", 2, "gloves", "手套", "Don't forget your ____ — it's freezing."),
    ("Clothes", "n", 2, "trainers", "運動鞋、球鞋", "You can't run in those shoes; wear your ____."),

    # ---------- House and Home ----------
    ("House", "n", 3, "duvet", "羽絨被、被子", "It's cold tonight, so use the thick ____."),
    ("House", "n", 3, "wardrobe", "衣櫃", "Hang your coat in the ____, not on the chair."),
    ("House", "n", 3, "cushion", "靠墊、抱枕", "There's an extra ____ on the sofa if you need it."),
    ("House", "n", 3, "gate", "大門、柵欄門", "Please close the ____ when you leave the garden."),
    ("House", "n", 2, "curtain", "窗簾", "Can you close the ____? The sun is in my eyes."),
    ("House", "n", 2, "shelf", "架子、層板", "Put the books back on the ____."),
    ("House", "n", 2, "tap", "水龍頭", "The ____ in the kitchen is dripping."),
    ("House", "n", 2, "oven", "烤箱", "The cake has to stay in the ____ for forty minutes."),
    ("House", "n", 2, "cupboard", "櫃子、櫥櫃", "The plates are in the ____ above the sink."),
    ("House", "n", 2, "blanket", "毯子", "Take a ____ — it gets cold at night."),

    # ---------- Food and Drink ----------
    ("Food", "n", 3, "aubergine", "茄子", "Cut the ____ into slices and fry it."),
    ("Food", "n", 3, "cabbage", "高麗菜、甘藍", "She made a salad with ____ and carrots."),
    ("Food", "n", 3, "lettuce", "萵苣、生菜", "Wash the ____ before you put it in the sandwich."),
    ("Food", "n", 3, "seafood", "海鮮", "This restaurant is famous for its ____."),
    ("Food", "n", 3, "slice", "薄片、一片", "Would you like a ____ of cake?"),
    ("Food", "v", 3, "boil", "煮、煮沸", "____ the eggs for four minutes."),
    ("Food", "v", 3, "fry", "煎、炒、炸", "____ the onions in a little oil."),
    ("Food", "n", 3, "pepper", "甜椒、胡椒", "Add some salt and ____ to the soup."),
    ("Food", "n", 2, "recipe", "食譜", "This is my grandmother's ____ for apple cake."),
    ("Food", "n", 2, "dessert", "甜點", "We had fruit for ____."),

    # ---------- Travel and Transport ----------
    ("Travel", "n", 3, "platform", "月台", "The train to York leaves from ____ 3."),
    ("Travel", "n", 3, "pavement", "人行道", "Walk on the ____, not in the road."),
    ("Travel", "n", 3, "roundabout", "圓環、迴轉道", "Take the second exit at the ____."),
    ("Travel", "n", 3, "harbour", "港口、港灣", "There were fishing boats in the ____."),
    ("Travel", "n", 3, "luggage", "行李", "You can leave your ____ at the hotel."),
    ("Travel", "n", 3, "return ticket", "來回票", "I'd like a ____ to Bristol, please."),
    ("Travel", "n", 3, "timetable", "時刻表", "Check the ____ to see when the next bus is."),
    ("Travel", "n", 3, "petrol", "汽油", "We need to stop for ____ before the motorway."),
    ("Travel", "n", 3, "passenger", "乘客", "Every ____ must wear a seat belt."),
    ("Travel", "n", 2, "ferry", "渡輪", "We took the ____ across to the island."),

    # ---------- Weather ----------
    ("Weather", "adj", 3, "foggy", "有霧的", "It was so ____ that we couldn't see the road."),
    ("Weather", "adj", 3, "humid", "潮濕的、悶熱的", "It's very ____ today — I can't stop sweating."),
    ("Weather", "n", 3, "thunder", "雷、雷聲", "The dog hides under the bed when there's ____."),
    ("Weather", "n", 3, "frost", "霜", "There was ____ on the car this morning."),
    ("Weather", "n", 3, "breeze", "微風", "A cool ____ came off the sea."),
    ("Weather", "n", 3, "heatwave", "熱浪", "During the ____, nobody went out at midday."),
    ("Weather", "adj", 3, "icy", "結冰的、冰冷的", "The roads are ____, so drive slowly."),
    ("Weather", "n", 3, "forecast", "天氣預報", "The ____ says it will rain tomorrow."),
    ("Weather", "n", 3, "shower", "陣雨", "Take an umbrella — there may be a ____ later."),
    ("Weather", "n", 2, "temperature", "溫度、氣溫", "The ____ dropped to two degrees last night."),

    # ---------- Work and Jobs ----------
    ("Work", "n", 3, "salary", "薪水、薪資", "He earns a good ____ but works very long hours."),
    ("Work", "n", 3, "colleague", "同事", "My ____ helped me finish the report."),
    ("Work", "n", 3, "overtime", "加班", "She worked ____ all week to finish the project."),
    ("Work", "v", 3, "apply", "申請、應徵", "I want to ____ for the job in the newspaper."),
    ("Work", "n", 3, "employee", "員工、雇員", "Every ____ gets four weeks' holiday."),
    ("Work", "n", 3, "employer", "雇主", "My ____ pays for my train ticket."),
    ("Work", "n", 3, "promotion", "升遷、晉升", "He got a ____ after two years in the company."),
    ("Work", "v", 3, "resign", "辭職", "She decided to ____ and start her own business."),
    ("Work", "adj", 3, "part-time", "兼職的", "He has a ____ job in a bookshop."),
    ("Work", "n", 2, "interview", "面試、訪談", "I have a job ____ on Monday morning."),

    # ---------- Shopping ----------
    ("Shopping", "n", 3, "receipt", "收據、發票", "Keep the ____ in case you want to change it."),
    ("Shopping", "n", 3, "refund", "退款", "I asked for a ____ because the shirt was too small."),
    ("Shopping", "n", 3, "bargain", "便宜貨、划算的交易", "At that price, it's a real ____."),
    ("Shopping", "n", 3, "changing room", "試衣間", "The ____ are at the back of the shop."),
    ("Shopping", "n", 3, "discount", "折扣", "Students get a ten per cent ____."),
    ("Shopping", "n", 3, "trolley", "推車、購物車", "Get a ____ — we need a lot of things."),
    ("Shopping", "n", 2, "queue", "隊伍、排隊", "There was a long ____ at the checkout."),
    ("Shopping", "n", 2, "sale", "特價、拍賣", "I bought this coat in the ____."),
    ("Shopping", "adj", 2, "expensive", "昂貴的", "That restaurant is too ____ for us."),
    ("Shopping", "n", 2, "cash", "現金", "Do you take ____ or only cards?"),

    # ---------- Feelings ----------
    ("Feelings", "adj", 3, "jealous", "嫉妒的、吃醋的", "He was ____ of his brother's new bike."),
    ("Feelings", "adj", 3, "embarrassed", "尷尬的、不好意思的", "She felt ____ when she forgot his name."),
    ("Feelings", "adj", 3, "relieved", "鬆一口氣的", "I was ____ when the exam was over."),
    ("Feelings", "adj", 3, "annoyed", "生氣的、惱怒的", "My dad was ____ because I came home late."),
    ("Feelings", "adj", 3, "confident", "有自信的", "She's ____ that she will pass the test."),
    ("Feelings", "adj", 3, "disappointed", "失望的", "We were ____ that the concert was cancelled."),
    ("Feelings", "adj", 3, "grateful", "感激的", "I'm really ____ for all your help."),
    ("Feelings", "adj", 3, "lonely", "孤單的、寂寞的", "He felt ____ after his friends moved away."),
    ("Feelings", "adj", 2, "nervous", "緊張的", "I always feel ____ before a match."),
    ("Feelings", "adj", 2, "proud", "驕傲的、自豪的", "Her parents were ____ of her results."),

    # ---------- Sport ----------
    ("Sport", "n", 3, "goalkeeper", "守門員", "Their ____ saved three shots in the second half."),
    ("Sport", "n", 3, "referee", "裁判", "The ____ gave a penalty in the last minute."),
    ("Sport", "n", 3, "racket", "球拍", "I left my tennis ____ in the changing room."),
    ("Sport", "n", 3, "championship", "錦標賽、冠軍賽", "Our school won the ____ last year."),
    ("Sport", "n", 3, "coach", "教練", "The ____ told us to run faster."),
    ("Sport", "n", 3, "tournament", "比賽、錦標賽", "He's playing in a tennis ____ this weekend."),
    ("Sport", "n", 3, "track", "跑道", "She runs around the ____ every morning."),
    ("Sport", "n", 3, "warm up", "暖身、熱身", "You should always ____ before you swim."),
    ("Sport", "n", 2, "stadium", "體育場、球場", "The match was played in a huge ____."),
    ("Sport", "v", 2, "score", "得分", "He ____ two goals in the first half."),

    # ---------- Education ----------
    ("Education", "n", 3, "term", "學期", "The new ____ starts in September."),
    ("Education", "n", 3, "diploma", "文憑、畢業證書", "She has a ____ in engineering."),
    ("Education", "n", 3, "pupil", "學生、小學生", "There are thirty ____ in the class."),
    ("Education", "v", 3, "revise", "複習、溫習", "I need to ____ for the history test."),
    ("Education", "n", 3, "lecture", "講座、授課", "We had a ____ on volcanoes this morning."),
    ("Education", "n", 3, "uniform", "制服", "We have to wear a ____ at school."),
    ("Education", "n", 3, "primary school", "小學", "My brother still goes to ____."),
    ("Education", "n", 2, "essay", "作文、論文", "I have to write an ____ about my town."),
    ("Education", "n", 2, "exam", "考試", "The ____ is on Friday morning."),
    ("Education", "n", 2, "break", "休息時間", "We play football during the lunch ____."),

    # ---------- Communications and Technology ----------
    ("Technology", "n", 3, "password", "密碼", "I can't log in — I've forgotten my ____."),
    ("Technology", "v", 3, "upload", "上傳", "It takes a while to ____ a video."),
    ("Technology", "v", 3, "download", "下載", "You can ____ the app for free."),
    ("Technology", "v", 3, "attach", "附上、夾帶", "Please ____ the photo to your email."),
    ("Technology", "n", 3, "signal", "訊號", "There's no ____ in the basement."),
    ("Technology", "n", 3, "software", "軟體", "The ____ needs updating."),
    ("Technology", "n", 3, "charger", "充電器", "Can I borrow your phone ____?"),
    ("Technology", "adj", 3, "wireless", "無線的", "The hotel has free ____ internet."),
    ("Technology", "n", 2, "keyboard", "鍵盤", "My ____ is dirty and some keys don't work."),
    ("Technology", "v", 3, "scroll", "捲動、滑動", "____ down to see the rest of the page."),

    # ---------- Health, Medicine and Exercise ----------
    ("Health", "n", 3, "appointment", "預約、約診", "I have an ____ with the dentist at four."),
    ("Health", "n", 3, "prescription", "處方、處方箋", "The doctor gave me a ____ for some pills."),
    ("Health", "n", 3, "symptom", "症狀", "A high temperature is the first ____ of the illness."),
    ("Health", "n", 3, "injection", "注射、打針", "The nurse gave me an ____ in my arm."),
    ("Health", "n", 3, "injury", "受傷、傷口", "He missed the match because of a knee ____."),
    ("Health", "v", 3, "cure", "治療、治好", "This medicine can ____ a bad cough."),
    ("Health", "n", 3, "chemist", "藥局、藥劑師", "You can buy it at the ____ on the corner."),
    ("Health", "n", 2, "medicine", "藥", "Take this ____ twice a day."),
    ("Health", "n", 2, "cough", "咳嗽", "I've had a bad ____ all week."),
    ("Health", "v", 2, "hurt", "痛、受傷", "My leg ____ when I run."),

    # ---------- Environment and Places ----------
    ("Environment", "n", 3, "pollution", "汙染", "There's too much ____ in big cities."),
    ("Environment", "n", 3, "litter", "垃圾（亂丟的）", "Please don't drop ____ in the park."),
    ("Environment", "v", 3, "recycle", "回收", "We ____ paper and glass at home."),
    ("Environment", "n", 3, "countryside", "鄉下、郊外", "We spent the weekend in the ____."),
    ("Environment", "n", 3, "waterfall", "瀑布", "The ____ is twenty metres high."),
    ("Environment", "n", 3, "jungle", "叢林、熱帶雨林", "They walked through the ____ for three days."),
    ("Environment", "n", 3, "desert", "沙漠", "It hardly ever rains in the ____."),
    ("Environment", "n", 3, "coast", "海岸", "We drove along the ____ to the next town."),
    ("Environment", "n", 3, "wood", "森林、樹林", "We picked mushrooms in the ____."),
    ("Environment", "n", 2, "path", "小徑、步道", "Follow the ____ to the beach."),

    # ---------- Entertainment and Media ----------
    ("Entertainment", "n", 3, "subtitles", "字幕", "The film is in French with English ____."),
    ("Entertainment", "n", 3, "documentary", "紀錄片", "We watched a ____ about wild animals."),
    ("Entertainment", "n", 3, "audience", "觀眾", "The ____ clapped for five minutes."),
    ("Entertainment", "v", 3, "rehearse", "排練", "The band ____ every Thursday evening."),
    ("Entertainment", "n", 3, "advertisement", "廣告", "There was an ____ for the new phone on TV."),
    ("Entertainment", "v", 3, "broadcast", "播出、廣播", "The match will be ____ live on Saturday."),
    ("Entertainment", "n", 3, "stage", "舞台", "She walked onto the ____ and started to sing."),
    ("Entertainment", "n", 3, "review", "評論、影評", "The film got a good ____ in the newspaper."),
    ("Entertainment", "n", 2, "channel", "頻道", "Change the ____ — I don't like this programme."),
    ("Entertainment", "n", 2, "concert", "音樂會、演唱會", "We're going to a ____ on Friday night."),

    # ---------- Language and Documents ----------
    ("Language", "v", 3, "translate", "翻譯", "Can you ____ this sentence into Chinese?"),
    ("Language", "n", 3, "punctuation", "標點符號", "Your writing is good, but check the ____."),
    ("Language", "n", 3, "paragraph", "段落", "Write a short ____ about your family."),
    ("Language", "n", 3, "caption", "圖片說明、字幕", "The ____ under the photo explains what it shows."),
    ("Language", "n", 3, "signature", "簽名", "The teacher needs your parents' ____."),
    ("Language", "n", 3, "envelope", "信封", "Put the letter in an ____ and post it."),
    ("Language", "n", 3, "notice", "公告、通知", "There's a ____ on the door about the water."),
    ("Language", "n", 2, "spelling", "拼字、拼寫", "Check the ____ of difficult words."),
    ("Language", "n", 2, "form", "表格", "Please fill in this ____ with your name and address."),
    ("Language", "n", 2, "passport", "護照", "Don't forget your ____ at the airport."),
]
