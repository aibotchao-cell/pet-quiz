
var BANK={"r1":[{"id":"r1a01","notice":"LIBRARY NOTICE\nThe book return box is out of order until Friday. Please return books to the desk on the ground floor. No fines will be charged this week.","q":"What does the notice tell people to do?","o":["Use a different place to return books","Pay their fines before Friday","Come back when the library reopens"],"a":0,"why":"The box is broken, so books go to the desk on the ground floor. B is wrong: no fines this week. C is wrong: only the box is out of order, not the library."},{"id":"r1a02","notice":"Hi Dan — the meeting has overrun, so I can't get the 6.15 train. I'll take the 7.40 and come straight to the restaurant, so don't wait for me at the station. Priya","q":"Why is Priya writing to Dan?","o":["To explain that she will arrive late","To ask him to meet her at the station","To say she cannot come this evening"],"a":0,"why":"She takes a later train but still comes to the restaurant. 'Don't wait for me at the station' rules out B; she is still coming, so C is wrong."},{"id":"r1a03","notice":"SHOP ASSISTANT WANTED\nSaturdays, 9–5. You must be over 16. Ask for a form in the shop — we cannot take applications by phone or email.","q":"How should people apply for the job?","o":["By phoning the shop","By going to the shop","By sending an email"],"a":1,"why":"'Ask for a form in the shop' plus 'we cannot take applications by phone or email' — the other two are explicitly refused."},{"id":"r1a04","notice":"Mum, practice is cancelled — the pitch is frozen. Coach says we'll train on Thursday instead. Can you pick me up at 4, an hour earlier than usual? Leo","q":"What does Leo ask his mother to do?","o":["Collect him earlier than normal","Take him to Thursday's training","Buy him some new boots"],"a":0,"why":"'pick me up at 4, an hour earlier than usual'. Thursday is information, not a request; boots are never mentioned."},{"id":"r1a05","notice":"SCHOOL SWIMMING GALA\nTickets £3, on sale at reception. Swimmers do not need a ticket but must be at the pool by 5.30.","q":"What does the notice say about the swimmers?","o":["They pay £3 like everybody else","They must arrive by 5.30","They should collect tickets from reception"],"a":1,"why":"'Swimmers do not need a ticket but must be at the pool by 5.30' — both A and C are contradicted by the same sentence."},{"id":"r1x06","q":"What will be different on Wednesdays?","notice":"SCHOOL LIBRARY\nFrom Monday 4 March the library will close at 5 pm on Wednesdays.\nOpening hours on all other days stay the same.","o":["It will open later.","It will close earlier.","It will be closed all day."],"a":1,"why":"'close at 5 pm on Wednesdays' — closing time moves earlier on that one day; opening hours otherwise unchanged, so B."},{"id":"r1x07","q":"What are buyers told to do?","notice":"BIKE SALE\nSaturday 10 am – 2 pm, car park behind the sports hall.\nCash only — we cannot accept cards.\nAll bikes checked before sale.","o":["Bring cash.","Arrive before 10 am.","Book a bike in advance."],"a":0,"why":"'Cash only — we cannot accept cards' is the instruction. No booking mentioned; arriving early is advice, not a rule."},{"id":"r1x08","q":"What does the notice say about adults?","notice":"SWIMMING POOL\nChildren under 8 must be with an adult at all times.\nOne adult may supervise a maximum of two children.","o":["They must swim with the children.","They can bring two children each.","They cannot enter the small pool."],"a":1,"why":"'One adult may supervise a maximum of two children' = 一位大人最多帶兩個。'with an adult' 不等於一定要一起下水。"},{"id":"r1x09","q":"What should customers know?","notice":"THE CORNER CAFÉ\nHot food: last orders 30 minutes before we close.\nDrinks and cakes are served until closing time.","o":["Hot food stops before the café closes.","The café closes earlier in winter.","Cakes are only sold in the morning."],"a":0,"why":"'last orders 30 minutes before we close' — 熱食比打烊早 30 分鐘停賣，飲料蛋糕到打烊。"},{"id":"r1x10","q":"What is the problem with the tennis courts?","notice":"TENNIS COURTS\nBook and pay online — the office no longer takes bookings.\nCourts 3 and 4 are closed this week while the surface is repaired.","o":["Two courts cannot be used.","The office is closed all week.","Bookings must be made by phone."],"a":0,"why":"'Courts 3 and 4 are closed this week' — 兩面場地停用。辦公室只是不再受理預約，不是關閉。"},{"id":"r1x11","q":"What does the club want members to do?","notice":"FILM CLUB — THURSDAY 7.30\nNo film has been chosen for this week.\nCome with a DVD and vote for what we watch.\nBringing a DVD does not guarantee it will be shown.","o":["Choose the film in advance.","Bring a DVD to the meeting.","Pay for the film they watch."],"a":1,"why":"'Come with a DVD and vote' — 帶片來投票。最後一句說明帶了不一定播，所以不是「事先決定」。"},{"id":"r1x12","q":"What should passengers do?","notice":"RAIL UPDATE\nEngineering work this weekend: buses replace trains between Ashford and Dover.\nJourneys will take about 40 minutes longer.","o":["Change trains at Ashford.","Allow extra time for the journey.","Buy tickets on the bus."],"a":1,"why":"'Journeys will take about 40 minutes longer' → 要多留時間。是巴士取代火車，不必換車；購票方式沒提。"},{"id":"r1x13","q":"How much does a student pay to see a special exhibition?","notice":"CITY MUSEUM\nEntry to the museum is free.\nSpecial exhibitions: £6 (students £3).\nClosed Mondays.","o":["Nothing.","£3.","£6."],"a":1,"why":"免費的是常設展；特展全票 £6、學生 £3，題目問學生 → £3。"},{"id":"r1x14","q":"Who can apply for the job?","notice":"PART-TIME HELP WANTED\nWeekend assistant at Bell's Bookshop.\nYou must be 16 or over.\nAsk at the counter for an application form.","o":["Anyone who likes books.","People aged 16 and above.","People who can work every day."],"a":1,"why":"'You must be 16 or over' — 16 歲以上。只有週末，所以不是每天。"},{"id":"r1x15","q":"What must people do to use the hall?","notice":"COMMUNITY HALL\nBookings must be made at least two weeks before your event.\nKeys are collected from the caretaker on the day.","o":["Book well before the event.","Collect the key a week early.","Pay the caretaker in cash."],"a":0,"why":"'at least two weeks before' = 最晚活動前兩週要訂；鑰匙是當天拿，不是提前一週。"}],"r2":[{"id":"r2x01","people":[{"name":"Sofia","desc":"wants to buy a present for her father, who loves cooking"},{"name":"Marcus","desc":"needs somewhere quiet in the city centre to work on his laptop for a few hours"},{"name":"Priya","desc":"would like to get fitter, but does not want to join a gym"},{"name":"Tomas","desc":"is looking for a one-day course at the weekend to learn a practical skill"},{"name":"Emma","desc":"wants something to do with her children, aged 7 and 9, on a wet Saturday"}],"options":[{"k":"A","txt":"Hartley Library — free Wi-Fi, silent study floor, open 9 am–8 pm. Hot drinks machine on level 2."},{"k":"B","txt":"Riverside Rowing Club — beginners' courses every Saturday morning. All equipment provided, £30."},{"k":"C","txt":"The Kitchen Drawer — pans, knives and gadgets for people who love cooking. Free gift wrapping."},{"k":"D","txt":"Westgate Leisure Centre — family fun swim with flumes, Saturdays 10–4, £4 per child."},{"k":"E","txt":"Green Fingers Centre — one-day workshop: build a wooden planter for your garden. Saturdays, village hall, £25."},{"k":"F","txt":"Move Well Studio — yoga and pilates classes, evenings and weekends. First class free."},{"k":"G","txt":"Book Nook Café — second-hand books and homemade cake. Laptops welcome before 6 pm."},{"k":"H","txt":"Hartley Photo Shop — printing, frames and camera repairs while you wait."}],"answer":[2,0,5,4,3],"why":["Keywords: present + father + loves cooking. C is a cookware shop with free gift wrapping — present solved. G is books and cake, nothing to do with cooking.","Keywords: quiet + laptop + city centre + a few hours. A has a silent study floor and free Wi-Fi. G allows laptops but is a café, so it is not quiet — the classic trap here.","Keywords: get fitter + not a gym. F offers yoga and pilates with a free first class. D is a leisure centre but it is swimming with children, not a fitness class.","Keywords: one-day + weekend + practical skill. E is a single Saturday workshop where you build something with your hands. B is a course, but it runs every Saturday, not one day.","Keywords: children aged 7 and 9 + wet Saturday + something to do. D is an indoor family swim with flumes. B is for adults learning to row, so age is wrong."]},{"id":"r2x02","lead_en":"Five people want to join an evening class. Read the descriptions of eight classes. Decide which class would be most suitable for each person.","lead_zh":"五個人想上夜間課程，從八門課中選最適合的（8 選 5，每個選項只能用一次）。","people":[{"name":"Marta","desc":"wants to cook simple meals for her family without spending a lot of money"},{"name":"Dev","desc":"would like to try painting, but has no materials of his own"},{"name":"Ruth","desc":"is looking for a class where she can practise speaking Spanish with other learners"},{"name":"Callum","desc":"needs a class that finishes late because he works until 8 pm"},{"name":"Nadia","desc":"wants to make her own clothes and repair things she already owns"}],"options":[{"k":"A","txt":"Everyday Cooking — cheap, healthy meals using basic ingredients. Tuesdays 6–7.30 pm. £5 per class."},{"k":"B","txt":"Spanish Conversation — for people who already know the basics. Thursdays 7–8.30 pm. Small groups only."},{"k":"C","txt":"Sewing and Repairs — bring your own machine or use ours. Learn to mend clothes and make simple items. Mondays 6.30–8 pm."},{"k":"D","txt":"Phone Photography — improve the pictures you take with the camera you already have. Wednesdays 8.15–9.45 pm."},{"k":"E","txt":"Painting for Beginners — watercolours, all materials provided. Tuesdays 8.15–9.45 pm."},{"k":"F","txt":"Restaurant Cooking — advanced techniques with a professional chef. Thursdays 6–8 pm. £60 per class."},{"k":"G","txt":"Spanish for Travellers — holiday phrases from scratch. Wednesdays 6–7.30 pm."},{"k":"H","txt":"Furniture Restoration — bring an old chair or table and learn how to repair it. Saturdays 10 am–12 pm."}],"answer":[0,4,1,3,2],"why":["Marta：便宜＋簡單家常菜 → A（£5、basic ingredients）。F 是高級餐廳技法且 £60。","Dev：想嘗試畫畫但沒有材料 → E（Painting for Beginners，all materials provided）。G 是手機攝影，與繪畫無關。","Ruth：已經會基礎、要練口說 → B（already know the basics + conversation）。G 是從零開始的旅遊會話。","Callum：要 8pm 後才到得了 → D（8.15 開始）。B 是 7pm、A 是 6pm，都太早。","Nadia：做衣服＋修補舊物 → C（mend clothes, make simple items）。H 是修家具，不是衣服。"]},{"id":"r2x03","lead_en":"Five people are looking for somewhere to stay for a weekend. Read the descriptions of eight places. Decide which place would suit each person best.","people":[{"name":"The Ahmed family","desc":"have two young children and want a place with a pool and a kitchen"},{"name":"Jon","desc":"is travelling alone and wants to meet other people in the evenings"},{"name":"Priya and Sam","desc":"want somewhere quiet in the countryside and are happy to walk everywhere"},{"name":"Ellie","desc":"is coming with her dog and needs parking for a large van"},{"name":"Mr Owen","desc":"has difficulty with stairs and wants to be close to the town centre"}],"options":[{"k":"A","txt":"Riverside Cottages — two-bedroom cottages with kitchen. Swimming pool open May–September. Parking for one car."},{"k":"B","txt":"The Bridge Hostel — shared rooms and a large kitchen. Music and games in the common room every evening."},{"k":"C","txt":"Hilltop Farm — three miles from the nearest village, no road access, paths only. Very quiet."},{"k":"D","txt":"Station Lodge — ground-floor rooms, two minutes from the station and five from the shops. Small car park, no vans."},{"k":"E","txt":"Oakfield House — dogs welcome, large gravel parking area, ten minutes' walk from the beach."},{"k":"F","txt":"The Old Mill — luxury rooms, no children under 12, restaurant on site."},{"k":"G","txt":"Seaview Flats — self-catering flats with kitchens, sea views, free parking for two vehicles."},{"k":"H","txt":"Market Square Hotel — in the town centre but up three flights of stairs, no lift."}],"answer":[0,1,2,4,3],"why":["Ahmed 一家：兩個小孩＋泳池＋廚房 → A（pool + kitchen，且沒有限制小孩）。F 不接受 12 歲以下。","Jon：一個人、晚上想認識人 → B（hostel，common room 每晚有活動）。","Priya & Sam：鄉間安靜、願意走路 → C（no road access, paths only）。","Ellie：帶狗＋大 van 要停車 → E（dogs welcome + large parking area）。D 明確不接受 van。","Mr Owen：爬樓梯有困難、要近市中心 → D（ground-floor rooms，離商店 5 分鐘）。H 在市中心但要爬三層、沒電梯。"]},{"id":"r2x04","lead_en":"Five students want to do a Saturday activity. Read the descriptions of eight clubs. Decide which club would suit each student best.","people":[{"name":"Tomas","desc":"wants to do something outdoors that does not cost anything"},{"name":"Leila","desc":"enjoys making things and would like to sell what she makes"},{"name":"Ben","desc":"is new at school and wants an activity where he will talk to people"},{"name":"Amara","desc":"is good at science and would like to compete against other schools"},{"name":"Jack","desc":"has to look after his little brother on Saturday mornings"}],"options":[{"k":"A","txt":"Running Club — meet at the park gates, 9 am, free. All speeds welcome; runs are planned by members."},{"k":"B","txt":"Craft Market Club — make jewellery and cards, then sell them at the monthly school market. £2 a week for materials."},{"k":"C","txt":"Debating Society — practise arguing both sides of a question. New members paired with an older student."},{"k":"D","txt":"Science Challenge — build and test machines, then enter the regional competition in June."},{"k":"E","txt":"Chess Club — quiet games in the library, all levels, no fees."},{"k":"F","txt":"Family Sports Morning — parents and younger children welcome; older students can help as coaches."},{"k":"G","txt":"Photography Walk — borrow a camera and photograph the town. £3 per session."},{"k":"H","txt":"School Garden — grow vegetables; the produce is sold to parents. Tools provided."}],"answer":[0,1,2,3,5],"why":["Tomas：戶外、免費 → A（park gates, free）。G 也是戶外但要 £3；H 是種菜，不算他說的「戶外活動」但收費？H 沒收費，可是題幹要 outdoor 且 free，A 最直接（跑步、公園、免費）。","Leila：做東西＋想賣 → B（make then sell at market）。H 也賣，但賣的是蔬菜不是她做的東西。","Ben：新來、想跟人講話 → C（debating，新成員會配對學長）。E 西洋棋很安靜。","Amara：擅長科學、想跟別校比 → D（regional competition）。","Jack：週六早上要顧弟弟 → F（younger children welcome，可帶弟弟一起去）。"]}],"r3":[{"id":"r3x01","title":"The café where broken things get a second life","passage":"On the first Saturday of every month, the back room of a community centre in Sheffield fills with people carrying broken lamps, torn jackets, silent radios and bicycles with flat tyres. This is a Repair Café, one of more than two thousand similar events now held around the world.\n\nThe idea is simple. Volunteers — retired engineers, dressmakers, students — mend whatever visitors bring, free of charge. The only cost is a part, if a new one is needed. 'We are not a shop,' says Helen Marsh, who organises the Sheffield event. 'People come for the conversation as much as for the repair. Half of them stay for an hour after their toaster has been fixed.'\n\nMarsh started the café in 2016, after reading that the average British household throws away thirty-five kilograms of electrical waste a year. Nine people came to the first session. Now more than sixty turn up each month, and there is a waiting list for the sewing table, which is always the busiest.\n\nNot everyone is convinced. 'Some of these repairs last a month,' says the owner of a repair shop two streets away, who did not want to be named. 'Then the customer comes to me anyway, and pays twice.' Others point out that most volunteers are over sixty, and that the skills they teach may disappear with them.\n\nSupporters answer with numbers. Last year the Sheffield volunteers mended 412 items, and only thirty came back. A survey of visitors found that almost two-thirds had since tried to repair something at home themselves, and a quarter had bought fewer new things as a result. Similar cafés have opened in schools, where pupils learn to solder and to sew.\n\nMarsh is careful not to sound too pleased. 'We are not solving the problem,' she says. 'A repair café is a small thing. But it changes how people think. Once you have watched someone open a kettle and find the loose wire, you stop believing that these objects are magic.'","items":[{"q":"What happens at the Repair Café?","o":["People bring broken things to be mended.","People buy second-hand objects cheaply.","People learn how to make lamps and radios."],"a":0,"why":"First paragraph: people carry in broken lamps, jackets, radios and bicycles. Nothing is sold and no one is taught to make things."},{"q":"What does Helen Marsh say about the visitors?","o":["They usually arrive with more than one object.","They often stay longer than the repair takes.","They prefer talking to the volunteers to shopping."],"a":1,"why":"'Half of them stay for an hour after their toaster has been fixed' — the visit is social, not just practical. A is never mentioned; C is a distortion of 'come for the conversation'."},{"q":"What is the repair shop owner's criticism?","o":["The café takes customers away unfairly.","The repairs do not always last.","The volunteers do not charge enough."],"a":1,"why":"'Some of these repairs last a month… then the customer comes to me anyway, and pays twice.' His complaint is about quality, not about competition."},{"q":"What does the survey suggest?","o":["Visitors change their behaviour after coming.","Most visitors return something the following month.","Visitors are unhappy with the quality of the repairs."],"a":0,"why":"Two-thirds tried to repair something at home; a quarter bought fewer new things. That is changed behaviour. C contradicts the thirty returned items."},{"q":"What does Marsh mean by 'you stop believing that these objects are magic'?","o":["You understand how things work instead of just accepting them.","You realise that most objects cannot be repaired.","You become interested in buying older objects."],"a":0,"why":"Magic = mysterious. Watching someone open a kettle removes the mystery, so you see objects as understandable machines. The other two options are not in the text."}]},{"id":"r3x02","title":"The village that bought its own bus","lead_en":"Read the article about a village bus service, then answer the questions.","lead_zh":"讀一篇關於村莊巴士的文章，選出每題正確答案（4 選 1，共 5 題）。","passage":"When the last bus company stopped serving Netherby, the village lost its only public transport. The nearest supermarket was nine miles away, and the timetable had been the only way for many older residents to get to a doctor's appointment.\n\nThe parish council's first idea was to ask the county for money. The county said it had none. The second idea, suggested by a retired mechanic named Alan Pryce, was to buy a minibus themselves. 'Everyone laughed,' he remembers. 'Then we worked out that a second-hand bus cost less than the village spent on taxis in a year.'\n\nThe bus was bought with £14,000 raised at car boot sales, quiz nights and a sponsored walk. A rota of fourteen volunteer drivers, all over sixty, was drawn up. Passengers pay one pound a journey, and the bus runs to the supermarket on Tuesdays and to the hospital on Thursdays. On Fridays it goes wherever the passengers ask — last month that meant a garden centre, and the month before, a fish market on the coast.\n\nNot everyone was enthusiastic. The county council pointed out that the service is not licensed to carry the public, and that volunteers are not subject to the same safety checks as professional drivers. Pryce accepts this, but says the alternative was no service at all: 'We are not trying to replace a bus company. We are trying to get Mrs Hughes to her sister's.'\n\nTwo neighbouring villages have now started similar schemes, and a national charity has published a guide based on Netherby's experience. The guide is careful to point out that the model depends on having people with time, a garage willing to do cheap repairs, and passengers who are patient. 'It works here,' says Pryce, 'because it is small and everyone knows everyone. If you tried it in a town, the paperwork would kill you.'","items":[{"q":"Why did the parish council first contact the county council?","o":["to complain about the bus company","to ask for financial help","to borrow a minibus","to find volunteer drivers"],"a":1,"why":"'ask the county for money. The county said it had none' → 要錢被拒。"},{"q":"What surprised people about Alan Pryce's idea?","o":["A bus could be bought so cheaply.","The council already owned a bus.","Taxis were more popular than buses.","Drivers were easy to find."],"a":0,"why":"'Everyone laughed… a second-hand bus cost less than the village spent on taxis in a year' → 便宜到難以置信。"},{"q":"What happens on Fridays?","o":["The bus goes to the hospital.","The bus stays in the village.","Passengers choose the destination.","The bus is used for shopping only."],"a":2,"why":"'it goes wherever the passengers ask' — 乘客決定去哪裡。"},{"q":"What is the county council's criticism?","o":["The drivers are too old.","The fares are too low.","The service is not officially approved.","The bus is not safe."],"a":2,"why":"'not licensed to carry the public' + 志工未受同樣的安全檢查 → 對外用語是「未經許可營運」，不是直接說車不安全。"},{"q":"What does Pryce say about copying the idea in a town?","o":["It would need more money.","It would be too much bureaucracy.","It would attract too many passengers.","It would need professional drivers."],"a":1,"why":"'the paperwork would kill you' — 文書作業（官僚流程）會壓垮你 = too much bureaucracy。"}]},{"id":"r3x03","title":"Learning to fail better","lead_en":"Read the article about a school robotics club, then answer the questions.","lead_zh":"讀一篇關於學校機器人社團的文章，選出每題正確答案（4 選 1，共 5 題）。","passage":"The first robot built by the Year 9 team at Cranford School did not move. It did not even switch on. The team had spent six weeks on it. 'We wanted to give up,' says Maya, now 15. 'Mr Haddad said, \"Fine. But first write down every reason it failed.\"'\n\nThat instruction turned out to be the most useful thing anyone taught them. The list filled two pages and included three mistakes they would have made again in the next robot. The club now begins every project with a 'what went wrong last time' session, and keeps the lists in a folder that new members are encouraged to read.\n\nCompetition rules, however, do not reward reflection. Teams are judged on whether the robot completes the task, and Cranford has never finished higher than eleventh. Mr Haddad is unbothered. 'The competition is a deadline, not the point,' he says. 'If we won, parents would think we were doing something special. We are not. We are teaching children that being wrong is information.'\n\nNot all the students agree. Two members left last year for a club at a nearby school that has won the regional final three times. 'I want to build things that work,' one of them told the school newspaper. 'Here we spend half our time talking about why things didn't.'\n\nThe evidence, though, is on Mr Haddad's side — at least according to a study of 4,000 secondary students, which found that those who were asked to analyse their own failed work improved more over a year than those who were simply told the right answer. The researchers suggest the effect comes from ownership: correcting someone else's mistake teaches you the correction, while finding your own teaches you how to look.\n\nCranford's current team has just finished its best robot yet. It moved on the first attempt, and completed two of the five tasks. Maya is pleased. 'Last year I would have called that a failure,' she says. 'Now I call it data.'","items":[{"q":"What did Mr Haddad ask the team to do after the first robot failed?","o":["start again immediately","explain the failure in writing","build a simpler robot","ask another team for help"],"a":1,"why":"'write down every reason it failed' → 用寫的把失敗原因列出來。"},{"q":"How does the club use the lists now?","o":["They are sent to parents.","They are used to mark new members.","They are read by new members.","They are entered into the competition."],"a":2,"why":"'keeps the lists in a folder that new members are encouraged to read'。"},{"q":"How does Mr Haddad feel about not winning?","o":["He is embarrassed.","He thinks the competition is unfair.","He does not mind.","He plans to enter a different competition."],"a":2,"why":"'Mr Haddad is unbothered' + 'the competition is a deadline, not the point' → 不在意。"},{"q":"Why did two students leave?","o":["They wanted to win prizes.","They preferred a club that builds working robots.","They did not like Mr Haddad.","Their parents made them change schools."],"a":1,"why":"'I want to build things that work' — 他們想去真的做出能動的東西的社團（那間常贏）。"},{"q":"What does the study suggest?","o":["Students learn more by finding their own mistakes.","Competitions harm students' confidence.","Teachers should correct work quickly.","Older students learn faster than younger ones."],"a":0,"why":"'finding your own teaches you how to look' — 自己找出錯誤學得更多。研究也說「只被告知正確答案」效果較差。"}]},{"id":"r3x04","title":"Why I started running at forty","lead_en":"Read the article about taking up a sport later in life, then answer the questions.","lead_zh":"讀一篇關於中年才開始運動的文章，選出每題正確答案（4 選 1，共 5 題）。","passage":"I was forty-one when my doctor said the word 'sedentary' as if it were a diagnosis. I had two children, a job that involved sitting, and a memory of being sporty at school that felt like it belonged to someone else.\n\nMy first run lasted four minutes. I had bought expensive shoes because I thought that was what people did, and I ran along the canal in the rain, and I hated every second. What made me go out again two days later was not motivation. It was that I had told my daughter I was going to.\n\nThe first month was mostly about learning to be bad at something in public. Runners are, on the whole, a forgiving group: the ones who pass you nod, and nobody has ever commented on my speed. The harder audience was internal. Every time I stopped to walk, a voice said I was not really a runner.\n\nThat voice quietened after about six weeks, when I noticed I was looking forward to Thursdays. By then the changes were small and unglamorous: I slept better, I stopped getting out of breath on the stairs, and I could carry both shopping bags at once. Nothing about my body looked different, which surprised me, because every article I had read promised visible results in a fortnight.\n\nTwo years on, I have run one half-marathon, badly, and I no longer think of myself as someone who cannot run. That is the real prize. The fitness came along on its own.\n\nMy advice to anyone starting at my age is to ignore the plans online that begin with 'week one: 5 km'. Find a route you like, go slower than feels sensible, and tell someone you are doing it. And if you miss a week — you will — do not treat it as the end of anything.","items":[{"q":"What made the writer go running a second time?","o":["The doctor's warning","A promise made to her daughter","The new shoes she had bought","A plan she found online"],"a":1,"why":"'I had told my daughter I was going to' → 對女兒的承諾，不是動機或醫生的話。"},{"q":"What was difficult during the first month?","o":["Other runners were unfriendly.","The weather was bad.","She felt she was not a real runner.","She could not find a good route."],"a":2,"why":"'The harder audience was internal… a voice said I was not really a runner' — 困難是自我懷疑，不是別人。"},{"q":"What surprised her after six weeks?","o":["how much weight she lost","that she looked forward to running","how fast she had become","that her daughter wanted to join her"],"a":1,"why":"'I was looking forward to Thursdays' + 'Nothing about my body looked different, which surprised me'。"},{"q":"What does she say about visible results?","o":["They came faster than expected.","They never came.","They were less important than expected.","They were the reason she continued."],"a":2,"why":"'That is the real prize. The fitness came along on its own' — 真正的收穫是心態，外型不是重點。"},{"q":"What is her main advice?","o":["Follow a training plan exactly.","Start with a long distance.","Run with a group.","Go gently and tell someone about it."],"a":3,"why":"'go slower than feels sensible, and tell someone you are doing it' — 慢一點、告訴別人（增加外部承諾）。"}]}],"r4":[{"id":"r4x01","title":"The year I learned to sail","passage":"I was forty-eight when my sister gave me a sailing course for my birthday. (1) ___ I had never been on a boat smaller than a ferry, and I was fairly sure I would hate it.\n\nThe first morning was a disaster. The instructor, a patient woman of about twenty-five, asked us to capsize the boat deliberately, so that we would know what to do if it happened by accident. (2) ___ For ten minutes I sat on the upturned hull, shivering, wondering how to explain to my sister that I wanted my money back.\n\nThings improved slowly. By the third week I could tie the knots without thinking, and I had stopped shouting at my husband every time the boat leaned. (3) ___\n\nWhat surprised me most was not the sailing itself. It was the fact that, for three hours each Saturday, I could not check my phone. (4) ___ I had not realised how rarely that happened.\n\nI still sail, two years later, though badly. My sister says the course was the best present she has ever given me. (5) ___ She is right, although not for the reason she thinks: what I really learned was how to be a beginner again.","sentences":[{"k":"A","txt":"The water was far colder than I expected."},{"k":"B","txt":"Instead, I discovered that I slept better on Saturday nights than on any other night of the week."},{"k":"C","txt":"I had imagined something peaceful, with a picnic and perhaps a glass of wine."},{"k":"D","txt":"There was no signal out there, and no way of pretending there was."},{"k":"E","txt":"It was not the sailing, she says, but the fact that I stopped being afraid of looking stupid."},{"k":"F","txt":"My husband, who had come along to watch, found this extremely funny."},{"k":"G","txt":"By the end of the course I could sail a small boat alone in light winds."},{"k":"H","txt":"I have since bought a boat of my own, which was probably a mistake."}],"answer":[2,0,6,3,4],"why":["C: the writer expected a gentle, elegant day ('picnic', 'glass of wine'), which contrasts with the next sentence, 'I was fairly sure I would hate it'. F is funny but belongs to the capsize scene, not here.","A: the capsize explains the cold water, and the next sentence ('shivering') confirms it. F (husband laughing) cannot come before the writer is on the hull.","G: a summary of progress at the end of the paragraph ('By the third week…'), and the next paragraph starts a new idea with 'What surprised me most'.","D: 'no signal' explains why she could not check her phone; the next sentence, 'how rarely that happened', needs that explanation first.","E: 'she says' picks up 'My sister says', and 'the fact that…' is then answered by 'She is right, although not for the reason she thinks'."]},{"id":"r4x02","title":"Moving to a new city","lead_en":"Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap.","lead_zh":"文章中挖掉五句，從 A–H 選出最適合放進每個空格的一句（每句只能用一次）。","passage":"I moved to Leeds for a job I was not sure I wanted. The flat I rented was chosen in twenty minutes, on a video call, from a different country. (1) ___ I had a sofa, a bed and a kettle, and no idea where anything was.\n\nThe first week was harder than I had expected. In my old city I knew which supermarket was open late and which bus went to the station without thinking. (2) ___ Every small decision took energy, and by Friday I was eating biscuits for dinner.\n\nWhat changed things was a mistake. I got on the wrong bus and ended up outside a bakery on the other side of the city. The woman behind the counter asked if I was new, and then told me about a market on Saturdays. (3) ___ Not the market itself, which turned out to be mostly vegetables, but the fact that a stranger had bothered to tell me.\n\nBy the third month I had a routine: the same café on Sunday mornings, the same walk along the river after work. (4) ___ I still did not have many friends, but I had places where people recognised me, and that turned out to be enough to stop me feeling invisible.\n\nLooking back, I would give one piece of advice to anyone doing the same thing. (5) ___ It feels like a waste of the first week, but it is the fastest way to stop being a visitor in your own life.","sentences":[{"k":"A","txt":"It was the first useful thing that had happened to me there."},{"k":"B","txt":"Here, even buying a loaf of bread required a decision."},{"k":"C","txt":"Do not try to be efficient in the first month."},{"k":"D","txt":"None of it was exciting, and that was exactly the point."},{"k":"E","txt":"The furniture arrived before I did, which was the only thing that went to plan."},{"k":"F","txt":"I had never used public transport before."},{"k":"G","txt":"The job, in the end, lasted less than a year."},{"k":"H","txt":"People in the north are famously friendly."}],"answer":[4,1,0,3,2],"why":["(1) 前一句說「在視訊裡二十分鐘就決定了房子」，後面說「有沙發、床、水壺，但不知道東西在哪」→ E（家具比我先到，唯一照計畫的）。","(2) 前一句「在舊城市不用想就知道哪家超市開很晚」，後面「每個小決定都耗力氣」→ B（在這裡連買條麵包都要決定）。","(3) 前一句是陌生人告訴我市集的事，後面「不是市集本身，而是有人願意告訴我」→ A（那是我在那裡遇到第一件有用的事）。","(4) 前一句列出固定的咖啡店、固定的散步路線 → D（這些都不刺激，而重點正是如此）。","(5) 後面說「感覺像浪費第一週，但這是最快不再覺得自己是訪客的方法」→ C（第一個月不要追求效率）。"]},{"id":"r4x03","title":"The night train","lead_en":"Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap.","lead_zh":"文章中挖掉五句，從 A–H 選出最適合放進每個空格的一句（每句只能用一次）。","passage":"My father had always wanted to take the night train to Scotland, and at seventy-two he finally had a reason: his brother had moved to Inverness. (1) ___ I offered to drive him to the airport instead, which he refused.\n\nWe left London at nine in the evening. The carriage was almost empty, and the man who checked our tickets told us we were in the wrong coach. (2) ___ He was right, but the coach we were supposed to be in was full of a school group, so we stayed where we were and nobody minded.\n\nSleeping on a train is not like sleeping in a bed. (3) ___ I woke at four, looked out, and saw nothing at all — no lights, no houses, just a dark shape that might have been a hill. My father was already awake, sitting up with a cup of tea he had made himself in the little kitchen at the end of the coach.\n\nAt six the light came up and the view changed completely. (4) ___ My father said nothing for twenty minutes, which for him is a very long time. Then he said, 'Your mother would have liked this,' and I realised he had not been asleep at all.\n\nWe arrived at half past eight, three hours late because of a problem with the line near Perth. (5) ___ My uncle was waiting on the platform with a sign he had made himself, which said our names spelled wrongly.","sentences":[{"k":"A","txt":"It was the first time he had mentioned her since the funeral."},{"k":"B","txt":"The train, he said, was the only civilised way to travel."},{"k":"C","txt":"Nobody seemed to think this was a problem."},{"k":"D","txt":"You are aware of every stop, every door, every change in the sound of the wheels."},{"k":"E","txt":"We were in coach F and should have been in coach C."},{"k":"F","txt":"Mountains appeared, then a river, then a town with no road into it."},{"k":"G","txt":"The tickets had cost more than flying."},{"k":"H","txt":"He had not travelled by train for thirty years."}],"answer":[1,4,3,5,2],"why":["(1) 後面「我提議開車送他去機場，他拒絕了」→ B（他說火車是唯一文明的旅行方式），說明他堅持搭火車的理由。","(2) 後面「他是對的，但那節車廂被學校團體佔滿，所以我們留在原位，沒人介意」→ E（我們在 F 車廂，應該在 C）。","(3) 後面「我四點醒來，往外看什麼都沒有」→ D（你會察覺每一次停車、每一扇門、輪子聲音的變化）。","(4) 前面「六點天亮，景色完全變了」→ F（山、河、沒有聯外道路的小鎮）。","(5) 前一句說誤點三小時，後面說叔叔在月台等 → C（似乎沒有人覺得這是問題）。"]},{"id":"r4x04","title":"Learning to cook one thing well","lead_en":"Five sentences have been removed from the text. Choose from sentences A–H the one which fits each gap.","lead_zh":"文章中挖掉五句，從 A–H 選出最適合放進每個空格的一句（每句只能用一次）。","passage":"For my first three years in my own flat I cooked the same six meals. They were not good, but they were fast, and speed was what I cared about. (1) ___ Then a friend stayed for a week and cooked for me every night, and I noticed something: she used fewer ingredients than I did, and it tasted better.\n\nI asked her how. She said she had spent a year learning to make one dish properly — a simple tomato sauce — and that everything else had come from it. (2) ___ I had assumed the way to get better was to learn more recipes.\n\nSo I tried it. For six weeks I made the same sauce every Sunday. (3) ___ The first was too sharp, the second too sweet, and the third tasted of nothing at all. By the fifth week I had stopped following the recipe and started tasting as I went, which is not something a recipe can teach you.\n\nThe odd result was that I stopped being afraid of cooking for other people. (4) ___ When you know one thing well, you can tell whether it is working, and if it is not, you usually know why.\n\nI am not a good cook now. I am a cook who is good at one sauce, and that has been enough to change how I eat. (5) ___ The answer is that the sauce is not the point; the point is having made something forty times and noticed what changed.","sentences":[{"k":"A","txt":"That seemed almost like cheating."},{"k":"B","txt":"I thought cooking was a talent you either had or did not."},{"k":"C","txt":"People sometimes ask why I did not learn five dishes instead."},{"k":"D","txt":"If it went wrong, I could order something."},{"k":"E","txt":"Each attempt was slightly less wrong than the one before."},{"k":"F","txt":"Before that, I had only ever cooked for myself."},{"k":"G","txt":"A recipe, after all, hides the thing that matters."},{"k":"H","txt":"My friend had trained as a chef for two years."}],"answer":[1,0,4,5,2],"why":["(1) 前一句說「快就好」，後面才出現轉折（朋友來煮）→ B（我以為做菜是天生才華，所以只求快、不覺得能學）。","(2) 前面說朋友花一年只學好一道醬，後面說「我以為變強的方法是學更多食譜」→ A（那聽起來幾乎像作弊）。","(3) 後面「第一次太酸、第二次太甜、第三次沒味道」→ E（每一次都比前一次錯得少一點）。","(4) 前面「我不再怕煮給別人吃」→ F（在那之前我只煮給自己吃過）。","(5) 後面「答案是醬不是重點」→ C（有人問我為什麼不學五道菜），一問一答。"]}],"r5":[{"id":"r5x01","title":"The homework club","passage":"When the library in Winton announced that it would open a homework club, few people expected it to be popular. The idea was to give teenagers a quiet place to study after school, with volunteers (1) ___ to help with subjects they found difficult. Within a month, forty students were (2) ___ every afternoon, and the library had to move the club into a larger room.\n\nMost of the volunteers are retired teachers. They do not (3) ___ the students' work; they ask questions until the students can find the answer themselves. 'It takes longer,' admits one volunteer, 'but it (4) ___ a real difference.'\n\nThe club is free, (5) ___ the library does ask parents to pay for printing. Attendance is highest in the weeks before exams, when the room is (6) ___ every afternoon. The only complaint comes from students who say it is sometimes too quiet to discuss their work.","items":[{"q":"(1)","o":["available","possible","ready","free"],"a":0,"why":"'volunteers available to help' = 有空可以幫忙的人。possible 不能修飾人；ready to help 意思接近，但 ready 指「自己準備好」，不是「可被找的人」。"},{"q":"(2)","o":["attending","arriving","turning up","reaching"],"a":2,"why":"'forty students were turning up every afternoon' = 每天下午都出現四十個學生。attend 需要受詞（attend the club）；arrive 要加 at/in；reach 也要受詞。"},{"q":"(3)","o":["do","correct","repair","mend"],"a":1,"why":"'They do not correct the students' work' = 不直接改正學生的作業（而是用問問題引導）。repair / mend 用於物品。"},{"q":"(4)","o":["makes","does","takes","gives"],"a":0,"why":"make a difference 是固定搭配（產生影響／有差別）。do/take/give 都不接 difference。"},{"q":"(5)","o":["although","but","however","despite"],"a":1,"why":"逗號後面接獨立子句，用 but。although 放句首要接子句；however 後面通常加逗號且較正式；despite 接名詞。"},{"q":"(6)","o":["full","complete","crowded","filled"],"a":0,"why":"the room is full every afternoon = 教室客滿。complete 指「完整的」；crowded 需要 with people 較自然；filled 要加 with。"}]},{"id":"r5x02","title":"Walking to school","lead_en":"Read the text and choose the best word for each gap.","lead_zh":"閱讀下面文章，選出最適合每個空格的字（4 選 1，共 6 題）。","passage":"Thirty years ago, most children in Britain walked to school. Today fewer than half do, and the (1) ___ are easy to guess: parents work further away, roads feel busier, and the school is often too far to walk.\n\nSome towns are trying to (2) ___ the habit back. In one experiment, five roads near a primary school were closed to cars for an hour each morning. The council expected complaints. (3) ___ , most parents said the streets felt safer, and the number of children walking rose by a third in six months.\n\nThe scheme is not free. It (4) ___ two staff to open and close the barriers, and some drivers simply ignore the signs. But the head teacher argues that the (5) ___ on health is worth the cost: children who walk arrive more awake and are (6) ___ to concentrate in the first lesson.","items":[{"q":"(1)","o":["causes","results","reasons","purposes"],"a":2,"why":"後面接「父母工作地點更遠、路更忙」都是原因 → reasons。causes 也可以但 reasons 是最自然搭配（the reasons are easy to guess）。"},{"q":"(2)","o":["bring","take","carry","put"],"a":0,"why":"bring back a habit = 把習慣找回來。take back 是「收回」，carry back 不搭。"},{"q":"(3)","o":["However","Therefore","Instead","Besides"],"a":2,"why":"前面期待抱怨、後面卻說多數家長覺得更安全 → 對比而且語氣是「結果相反」→ Instead（結果反而）。However 只表轉折，這裡強調「反而」。"},{"q":"(4)","o":["takes","spends","costs","uses"],"a":0,"why":"It takes + 人 + 時間/人力 = 需要（兩名人力）。spend 主詞要是人；cost 主詞是事物但接錢。這裡是人力 → takes。"},{"q":"(5)","o":["effect","change","difference","condition"],"a":0,"why":"the effect on health = 對健康的影響。difference 要說 make a difference to；condition 是狀況。"},{"q":"(6)","o":["able","possible","probable","capable"],"a":0,"why":"be able to concentrate = 能夠專心。possible 不能以人作主詞；capable 要接 of。"}]},{"id":"r5x03","title":"The book club that nobody joined","lead_en":"Read the text and choose the best word for each gap.","lead_zh":"閱讀下面文章，選出最適合每個空格的字（4 選 1，共 6 題）。","passage":"When Hana started a book club at her local library, she expected ten or twelve people. Three came to the first meeting, and one of them was her neighbour, who had (1) ___ promised to come.\n\nShe decided to give it six months. Instead of advertising more, she changed the (2) ___ : short books only, nothing over 200 pages, and no classics. The (3) ___ was immediate — eight people at the next meeting, and eleven the month after.\n\nHana thinks the problem had been the books themselves. 'People want to read, but they are (4) ___ of committing to 500 pages they might hate,' she says. 'A short book is a small risk.'\n\nThe club now has a waiting list. Hana has been (5) ___ to start a second group on Saturdays, but she is not sure. 'The reason it works is that everybody talks,' she says. 'If it gets too big, the quiet ones stop speaking, and then it is just me (6) ___ a lecture.'","items":[{"q":"(1)","o":["only","just","still","yet"],"a":0,"why":"one of them was her neighbour, who had only promised to come = 只是因為答應過才來（暗示不情願）。just 也可，但 only 與『三個人裡有一個是…』的語氣最合。"},{"q":"(2)","o":["rules","plans","orders","laws"],"a":0,"why":"後面列的是規則（只看短書、不看經典）→ the rules。plans 是計畫內容，orders/laws 語氣不對。"},{"q":"(3)","o":["answer","effect","end","reason"],"a":1,"why":"the effect was immediate = 效果立刻出現（人數從 3 變 8、11）。answer 是回答問題用。"},{"q":"(4)","o":["afraid","worried","nervous","frightened"],"a":0,"why":"be afraid of + V-ing = 害怕做某事。afraid of committing 最自然；worried about 要換介系詞。"},{"q":"(5)","o":["asked","told","said","spoken"],"a":0,"why":"has been asked to start = 被請求開第二團。tell/say 不用這種被動句型；spoken to 要加 to。"},{"q":"(6)","o":["giving","making","doing","taking"],"a":0,"why":"give a lecture = 講課（固定搭配）。make/do/take 都不與 lecture 這樣搭配。"}]}],"r6":[{"id":"r6x01","title":"A letter to a pen friend","passage":"Dear Katy,\nThanks for your letter — it was great to hear (1) ___ you. Sorry I haven't written for so long, but I have been busy (2) ___ my exams.\nYou asked about my summer plans. My family is going to Scotland (3) ___ the first time, and we are staying in a small house near a loch. My father says we will have to take waterproof clothes, (4) ___ case it rains every day.\nI am also trying to save money, because my friend and I want to go to a music festival in August. Tickets cost (5) ___ arm and a leg, so I have stopped buying coffee at school.\nAnyway, I had better finish — my mother is waiting (6) ___ me to help with dinner.\nWrite soon,\nNina","items":[{"q":"(1)：it was great to hear ___ you.","accept":["from"],"why":"hear from somebody = 收到某人的消息。"},{"q":"(2)：I have been busy ___ my exams.","accept":["with"],"why":"be busy with + 名詞（be busy doing sth 也可以，但這裡接名詞）。"},{"q":"(3)：My family is going to Scotland ___ the first time.","accept":["for"],"why":"for the first time = 第一次，固定搭配。"},{"q":"(4)：take waterproof clothes, ___ case it rains.","accept":["in"],"why":"in case = 以防萬一，後面接子句。"},{"q":"(5)：Tickets cost ___ arm and a leg.","accept":["an"],"why":"cost an arm and a leg = 貴得要命，冠詞是 an。"},{"q":"(6)：my mother is waiting ___ me to help.","accept":["for"],"why":"wait for somebody to do something。"}]},{"id":"r6x02","title":"Email about a school trip","lead_en":"Read the email and write ONE word for each gap.","lead_zh":"閱讀這封 email，每個空格填入一個字（共 6 題，只寫一個字）。","passage":"Hi Sam,\n\nThanks for your message — it was great to hear (1) ___ you. I am sorry I did not reply earlier, but we have been busy (2) ___ the school trip.\n\nWe went to the science museum on Thursday. It was much better (3) ___ I expected. There was an exhibition about space, and we were allowed to try the equipment, (4) ___ was the best part.\n\nThe only problem was the journey. The coach broke (5) ___ about twenty miles from the museum, so we arrived an hour late. Luckily the driver had a phone, (6) ___ he called the garage and someone came quite quickly.\n\nWrite soon and tell me about your holiday.\n\nTom","items":[{"q":"(1)","accept":["from"],"why":"hear from somebody = 收到某人的消息。"},{"q":"(2)","accept":["with"],"why":"be busy with something = 忙於某事。"},{"q":"(3)","accept":["than"],"why":"much better than = 比…好得多（比較級用 than）。"},{"q":"(4)","accept":["which"],"why":"逗號後的非限定關係代名詞，指前面整件事 → which。"},{"q":"(5)","accept":["down"],"why":"break down = 拋錨（車子故障）。"},{"q":"(6)","accept":["so"],"why":"前面有手機 → 所以打電話叫修車廠，因果關係用 so。"}]},{"id":"r6x03","title":"Article about a park run","lead_en":"Read the article and write ONE word for each gap.","lead_zh":"閱讀這篇文章，每個空格填入一個字（共 6 題，只寫一個字）。","passage":"Every Saturday morning at nine o'clock, about three hundred people meet in the park and run five kilometres. Nobody wins, nobody pays, and (1) ___ is no medal at the end.\n\nThe idea started in 2004 (2) ___ a small group of friends in London. They wanted to run regularly but found that organised races were expensive and (3) ___ competitive. Their answer was simple: a free weekly run that anybody could join, including people (4) ___ had never run before.\n\nToday there are more than two thousand park runs around the world. The rules have not changed much. You run at your own speed, you can walk (5) ___ you want to, and you only need to register once.\n\nOrganisers say the success is not really about running. 'People come for the exercise,' says one volunteer, 'but they stay (6) ___ of the people they meet. It is a social club that happens to move.'","items":[{"q":"(1)","accept":["there"],"why":"there is no medal = 沒有獎牌（there is 句型）。"},{"q":"(2)","accept":["with"],"why":"start with a group of friends = 由一小群朋友開始。"},{"q":"(3)","accept":["too"],"why":"expensive and too competitive = 太競爭（too + 形容詞，負面）。"},{"q":"(4)","accept":["who","that"],"why":"關係代名詞指人 → who（口語也可 that）。"},{"q":"(5)","accept":["if","when"],"why":"you can walk if you want to = 想走就走（條件）。when 也可但 if 最自然。"},{"q":"(6)","accept":["because"],"why":"they stay because of the people = 因為人才留下來（because of + 名詞）。"}]},{"id":"r6x04","title":"Notice about a swimming class","lead_en":"Read the notice and write ONE word for each gap.","lead_zh":"閱讀這則公告，每個空格填入一個字（共 6 題，只寫一個字）。","passage":"ADULT SWIMMING CLASSES\n\nClasses are held on Tuesday evenings (1) ___ 7 and 8 o'clock. They are suitable for adults (2) ___ can swim a little but want to improve their technique.\n\nThe course lasts ten weeks and (3) ___ £60 in total, which works out (4) ___ £6 a lesson. Payment is due before the first class.\n\nYou will need to bring your own towel and goggles. We recommend arriving ten minutes early, (5) ___ you will need time to change.\n\nPlaces are limited to twelve, so please book early. If you have (6) ___ questions, ask at the reception desk.","items":[{"q":"(1)","accept":["between"],"why":"between 7 and 8 o'clock = 七點到八點之間。"},{"q":"(2)","accept":["who","that"],"why":"關係代名詞指 adults → who。"},{"q":"(3)","accept":["costs"],"why":"The course costs £60 = 課程費用 £60（主詞是課程）。"},{"q":"(4)","accept":["at"],"why":"work out at = 平均算下來是（金額）。"},{"q":"(5)","accept":["because","as","since"],"why":"後面解釋原因（需要時間換衣服）→ because。"},{"q":"(6)","accept":["any"],"why":"if you have any questions = 如果有任何問題。"}]}],"l1":[{"id":"l1a01","audio":"audio/p1_1.mp3","script":[["W","Excuse me, is this the train to Bristol?"],["M","It was, but there's been a change. The Bristol train now leaves from platform 6, not platform 4."],["W","Platform 6? The screen still says 4."],["M","They haven't updated it yet. It's been like that all morning."],["W","Do I need to change my ticket?"],["M","No, your ticket's fine. Just show it at the barrier."],["W","And it goes in four minutes, you said?"],["M","Four minutes. You'd better hurry — it's the far end of the platform."],["W","Thank you. Platform 6, then."]],"q":"Which platform should the woman go to?","o":["Platform 4","Platform 6","Platform 8"],"a":1,"why":"'now leaves from platform 6, not platform 4' — the screen is out of date, so 4 is the trap."},{"id":"l1a02","audio":"audio/p1_2.mp3","script":[["W","Hello, this is Dr Patel's surgery. Your check-up on Thursday at half past three has had to be cancelled, because Dr Patel is ill. I've booked you in for Friday at ten instead, with the same doctor. If that isn't convenient, please call us back before Thursday lunchtime. Please bring a list of any medicines you're taking, as the computer system is being updated and we can't see your notes."]],"q":"When is the new appointment?","o":["Thursday at 3.30","Friday at 10.00","Monday at 4.00"],"a":1,"why":"Friday at ten is the booked appointment; Thursday 3.30 is the one cancelled."},{"id":"l1a03","audio":"audio/p1_3.mp3","script":[["M","Hi, I left my bag in the changing room this morning."],["W","What colour is it?"],["M","Blue — a small sports bag. It has my swimming things in it."],["W","And when did you notice it was missing?"],["M","After my swim, about eleven. I thought I'd left it by the showers."],["W","We've got a blue bag here, but it was handed in at the pool, not in the changing room. Is there a book in it?"],["M","Yes, a library book. And a pair of goggles."],["W","Then it's yours. You can collect it from reception after two — we're closed for lunch until then."]],"q":"Where was the bag found?","o":["In the changing room","At the pool","At reception"],"a":1,"why":"'handed in at the pool, not in the changing room' — reception is only where he collects it."},{"id":"l1a04","audio":"audio/p1_4.mp3","script":[["W","Are you still having guitar lessons on Tuesdays?"],["M","I've changed to Wednesdays. Same teacher, same time — four o'clock."],["W","Why the change?"],["M","Football practice moved to Tuesday, so I couldn't do both."],["W","Same price?"],["M","Actually it's two pounds more, but the teacher's really good."],["W","I might join you. Is there room in the class?"],["M","One place, I think. Ask at the office."]],"q":"What has changed about the lessons?","o":["The day","The teacher","The time"],"a":0,"why":"'I've changed to Wednesdays' — the teacher and the time (four o'clock) are unchanged; only the price is mentioned as extra, not asked."},{"id":"l1a05","audio":"audio/p1_5.mp3","script":[["M","Hi, it's Rob. About the bike you wanted to buy — I've decided not to sell it after all, because my brother's taking it. Sorry about that. But he's selling his own bike, if you're still interested. It's newer than mine, though he wants fifty pounds more. Give me a call tonight and I'll send you a photo. I'm out tomorrow, so tonight's best."]],"q":"What does Rob say?","o":["He has sold the bike to his brother.","His brother is selling a bike.","He wants more money for his bike."],"a":1,"why":"'my brother's taking it' (not buying — it is not sold yet) and 'he's selling his own bike'. The extra money is what the brother wants, not Rob."},{"id":"l1a06","audio":"audio/p1_6.mp3","script":[["W","Good morning, shoppers. The escalator to the first floor is out of order. Please use the stairs beside the café, or the lift at the back of the store. The lift is small, so if you have a pushchair, the stairs may be quicker. The first-floor café is open as usual, and staff at the desk can help you carry anything heavy. We apologise for any inconvenience."]],"q":"How can customers reach the first floor?","o":["By using the escalator","By using the stairs beside the café","By waiting for the escalator to be repaired"],"a":1,"why":"'use the stairs beside the café, or the lift at the back' — the escalator is out of order, and no repair time is given."},{"id":"l1a07","audio":"audio/p1_7.mp3","script":[["W","Did you hand in your trip form?"],["M","I gave it to Mr Hale, but he says I need my parents' signature — I only signed it myself."],["W","Didn't you read the letter? It was on the second page."],["M","I did read it. I just forgot."],["W","You'll have to take it home tonight, then. The deadline is tomorrow."],["M","What if my mum's working late?"],["W","Then get your dad to sign it. Anyone at home will do."]],"q":"What must the boy do?","o":["Hand the form to a different teacher","Get a parent to sign the form","Ask for more time to finish the form"],"a":1,"why":"'I need my parents' signature' — the form itself is already handed in; the deadline cannot be moved."},{"id":"l1x08","audio":"audio/l1x08.mp3","script":[["W","A coffee, please. Actually no — it's so hot today. Do you have anything cold?"],["M","Orange juice, lemonade, or iced tea. The lemonade's fresh; I made it this morning."],["W","Is the orange juice fresh too?"],["M","It's from a bottle, I'm afraid. The iced tea's the one the students always buy."],["W","Does the lemonade have much sugar in it?"],["M","Not much — I only add a little. The iced tea's the sweet one."],["W","I'll have the lemonade, then. Large, please."],["M","Ice in it? It's already in the fridge."],["W","Yes, please. And no straw."]],"q":"What does the woman order?","o":["A large coffee","A large lemonade","A small orange juice"],"a":1,"why":"她一開口說咖啡，馬上改口要冷的；最後是 'the lemonade… Large' → 大杯檸檬水。陷阱是那句 'A coffee, please'。"},{"id":"l1x09","audio":"audio/l1x09.mp3","script":[["M","Excuse me, which bus goes to the museum?"],["W","The number 8 stops right outside. The 12 goes near it, but you'd have to walk back two streets."],["M","Two streets? Is it far?"],["W","Not far — about ten minutes, but it's uphill. There's a tram from the station as well."],["M","I've got a day ticket for buses. Does it cover the tram?"],["W","No, trams are separate. Buses only, I'm afraid."],["M","Right, I'll wait for the 8."],["W","It comes every twelve minutes. The next one's at quarter past."]],"q":"Which bus should the man take?","o":["The number 8","The number 12","Either bus"],"a":0,"why":"'The number 8 stops right outside' → 8 號直達門口。12 號要走兩條街（而且是上坡），所以不是『都可以』。"},{"id":"l1x10","audio":"audio/l1x10.mp3","script":[["W","We said half past seven, didn't we?"],["M","The film starts at eight, so let's meet at a quarter past seven instead — the queue's always long."],["W","Is it? Last time we walked straight in."],["M","That was a Tuesday. It's Friday today, and the new Bond film opened last night."],["W","Good point. Quarter past, then. Where — inside or outside?"],["M","Outside, by the ticket machines. If I'm late, get the tickets and wait for me."],["W","Fine. Outside the cinema, not inside."]],"q":"What time will they meet?","o":["7.15","7.30","8.00"],"a":0,"why":"'meet at a quarter past seven instead' → 7.15。7.30 是原本的時間（被改掉），8.00 是電影開演。"},{"id":"l1x11","audio":"audio/l1x11.mp3","script":[["M","I've lost my gloves somewhere. I had them on the bus."],["W","Was your wallet in the same bag?"],["M","No, that's here. Just the gloves — the blue ones."],["W","You had them when you came in. I saw you put something in your coat pocket."],["M","That was my phone. Oh — maybe the sports hall? I took them off to play."],["W","Ring them. They keep lost property for a month."],["M","They close at six. I'll call in the morning."]],"q":"What has the man lost?","o":["His wallet","His bag","His gloves"],"a":2,"why":"'Just the gloves' — 錢包還在、只有手套不見。bag 只是話題，沒丟。"},{"id":"l1x12","audio":"audio/l1x12.mp3","script":[["W","Will it be good for the picnic tomorrow?"],["M","The morning's fine, but rain comes in around four, so take the food early."],["W","Four? The forecast on my phone said sunny all day."],["M","That's for the coast. We're inland — the rain always reaches us first."],["W","Then we'll leave straight after breakfast. Can you bring the big blanket?"],["M","It's in the car already. Are the boys coming?"],["W","Yes, and Sam's bringing a ball."]],"q":"What will the weather be like tomorrow?","o":["Rainy all day","Fine until the afternoon","Sunny all day"],"a":1,"why":"'The morning's fine, but rain comes in around four' → 下午才下雨。all day sunny 是天氣預報講的，不是當地實際。"}],"l2":[{"id":"l2a01","audio":"audio/p2_1.mp3","script":[["W","I was going to take the train to the airport, but it's twice the price now."],["M","What will you do instead?"],["W","My brother has offered to drive me. It means leaving at five in the morning, though."],["M","Five? The flight's at nine, isn't it?"],["W","It is, but he wants to miss the traffic on the ring road."],["M","Fair enough. Shall I book a taxi in case he changes his mind?"],["W","No need. He never changes his mind."]],"q":"How will the woman get to the airport?","o":["By train","Her brother will drive her","By taxi"],"a":1,"why":"'My brother has offered to drive me' — the train is now too expensive; five in the morning is the time, not a different plan."},{"id":"l2a02","audio":"audio/p2_2.mp3","script":[["M","I went into town for a jacket, but they'd sold out in my size."],["W","So you came back with nothing?"],["M","Not quite — I got these boots instead. Same price as the jacket, actually."],["W","They're nice. Are they waterproof?"],["M","The shop said they were, but the label doesn't mention it."],["W","Keep the receipt, then. And the jacket?"],["M","They're getting more in next week. I'll go back on Saturday."]],"q":"What did the man buy?","o":["A jacket","Some boots","Nothing"],"a":1,"why":"'I got these boots instead' — the jacket was sold out in his size; 'same price as the jacket' is a distractor."},{"id":"l2a03","audio":"audio/p2_3.mp3","script":[["W","Did you hear about the concert on Saturday?"],["M","It's been moved to next month. The singer lost her voice, apparently."],["W","That's a shame. At least the tickets are still valid."],["M","They are, but I can't go next month — I'm away that week."],["W","Can you get your money back?"],["M","Only if I ask before Friday. I'll do it online tonight."],["W","Let me know if it works. I might do the same."]],"q":"Why has the concert been postponed?","o":["The singer is ill","The tickets were not selling","The hall is being repaired"],"a":0,"why":"'The singer lost her voice' — the reason is health. The tickets remain valid, so B is not implied."},{"id":"l2a04","audio":"audio/p2_4.mp3","script":[["W","Could you water the plants while I'm away? The key's with the neighbour."],["M","Of course. Do you want me to put the rubbish out as well?"],["W","No, my son's doing that on Wednesday. Just the plants, thanks."],["M","How often? They looked a bit dry last time."],["W","Every other day. The ones by the window need more than the others."],["M","And the neighbour knows I'm coming?"],["W","I'll tell her tonight. She's in after six."]],"q":"What does the woman want the man to do?","o":["Water the plants","Take out the rubbish","Look after the neighbour's key"],"a":0,"why":"'Just the plants, thanks' — the rubbish is her son's job, and the key is with the neighbour, not for him to collect."},{"id":"l2a05","audio":"audio/p2_5.mp3","script":[["M","Have you decided which subject to take next year?"],["W","I wanted to do history. My parents thought geography would be more useful."],["M","And what did your teacher say?"],["W","She said I was strongest in science, actually."],["M","So which one did you pick?"],["W","In the end I chose what my teacher suggested — chemistry."],["M","History will still be there if you change your mind."]],"q":"Which subject will the girl take?","o":["History","Geography","Chemistry"],"a":2,"why":"'what my teacher suggested — chemistry'. History was her own wish and geography was her parents' — both are traps."},{"id":"l2a06","audio":"audio/p2_6.mp3","script":[["W","Two tickets, please. How much is that?"],["M","They're twelve pounds each, but students pay eight. Your son's a student, isn't he?"],["W","He is. Do I need to show anything?"],["M","His student card, at the door. And is he under sixteen?"],["W","He's fifteen."],["M","Then that's twenty pounds altogether."],["W","Can I pay by card?"],["M","Card or cash, both fine."]],"q":"How much does the woman pay?","o":["£16","£20","£24"],"a":1,"why":"One adult at £12 plus one student at £8 = £20. £24 is two adult tickets — the number you hear first."},{"id":"l2x07","audio":"audio/l2x07.mp3","script":[["W","Hello, this is the Riverside Dental Centre. We're calling to confirm your appointment on Thursday at ten past four with Dr Patel. If you need to change it, please call before Wednesday, as Thursday morning is fully booked. Please arrive five minutes early and bring your insurance card. Our number is on your card."]],"q":"Why is the woman calling?","o":["To cancel an appointment","To confirm an appointment","To make an appointment"],"a":1,"why":"'calling to confirm your appointment' — 是確認。取消要打去改時間，這通不是。"},{"id":"l2x08","audio":"audio/l2x08.mp3","script":[["M","Good afternoon, customers. The shop will close in fifteen minutes, at half past five. Please take your shopping to the tills now, as the self-service machines are being repaired. Anything you don't want can be left at the desk by the door. The café on the first floor stays open until seven."]],"q":"What is the shop announcing?","o":["That it is closing soon","That the café is closed","That the tills are broken"],"a":0,"why":"'close in fifteen minutes, at half past five' → 快打烊。café 反而開到七點；自助結帳機在修，但人工櫃檯可以用。"},{"id":"l2x09","audio":"audio/l2x09.mp3","script":[["W","The tour begins at the gate at eleven. We climb the main tower first, then the gardens, and finish in the old kitchen. The stairs are narrow, so please wear comfortable shoes. Don't bring large bags — there's nowhere to leave them, as the cloakroom is being repaired. Cameras are fine, but no flash inside the tower."]],"q":"What are visitors told not to bring?","o":["Cameras","Large bags","Children"],"a":1,"why":"'Don't bring large bags' — 寄物處在維修，沒地方放。相機可以帶，只是不能用閃光。"},{"id":"l2x10","audio":"audio/l2x10.mp3","script":[["M","One more thing about the essay — I've put the deadline back to Friday because the computers were down on Monday. Same word count, same title. Email it to me, not to the office, and put your name in the file name. If you're stuck, come and see me on Tuesday afternoon; I'm not in on Wednesday."]],"q":"What has changed?","o":["The word count","The title","The deadline"],"a":2,"why":"'put the deadline back to Friday' → 期限延到週五。字數、題目、繳交方式（email 給老師）都沒變。"},{"id":"l2x11","audio":"audio/l2x11.mp3","script":[["W","The six o'clock yoga class is cancelled this week because the room is being painted. If you'd like, you can come to the seven-thirty class instead — there are still places, and it's the same teacher. Please book online so we know the numbers. Classes go back to normal next Monday."]],"q":"What can students do?","o":["Join a later class","Use a different room","Get their money back"],"a":0,"why":"六點的課取消，可改上七點半 → 更晚的課。教室在油漆，所以不是換教室；沒有提到退費。"},{"id":"l2x12","audio":"audio/l2x12.mp3","script":[["M","Traffic news at five o'clock. The coast road is closed in both directions after a lorry lost its load near the bridge. Drivers heading east should use the motorway — it will add about ten minutes. The bridge itself is open to pedestrians. We'll bring you another update at half past five."]],"q":"What should drivers heading east do?","o":["Use the motorway","Wait at the bridge","Take the coast road"],"a":0,"why":"'should use the motorway' — 海岸公路雙向封閉（貨車掉貨），東行改走高速公路，多十分鐘。"}],"l3":[{"id":"l3x01","audio":"audio/p3.mp3","script":[["M","Good morning, and welcome to the Winton Bike Festival. Before we start, here is some information for the day."],["M","The festival opens at nine and finishes at six, when the park closes. The first race begins at eleven, by the main gate, and there are races for all ages."],["M","If you don't have a bike, you can hire one for two pounds an hour from the tent near the lake. Children under eight must wear a helmet at all times — no exceptions."],["M","Food and drinks are available from the café all day, and the prize-giving will take place in the big tent at five o'clock."],["M","Finally, please put your rubbish in the bins near the entrance. Enjoy your day."]],"passage":"The festival opens at nine and finishes at (1) ___ , when the park closes. The first race begins at (2) ___ , by the main gate. If you don't have a bike, you can hire one for (3) ___ pounds an hour from the tent near the lake. Children under (4) ___ must wear a helmet at all times. The prize-giving will take place in the big (5) ___ at five o'clock. Finally, please put your rubbish in the (6) ___ near the entrance.","items":[{"q":"(1) finishes at ___","accept":["six","6","6.00","six o'clock"],"why":"'finishes at six, when the park closes' — the opening time, nine, is the number you hear first."},{"q":"(2) first race begins at ___","accept":["eleven","11","11.00","eleven o'clock"],"why":"'The first race begins at eleven, by the main gate' — the gate is the place, not the time."},{"q":"(3) hire a bike for ___ pounds an hour","accept":["two","2","£2"],"why":"'for two pounds an hour' — the tent and the lake are location details."},{"q":"(4) children under ___ must wear a helmet","accept":["eight","8"],"why":"'Children under eight must wear a helmet at all times' — under eight, not eight and under."},{"q":"(5) prize-giving in the big ___","accept":["tent"],"why":"'in the big tent at five o'clock' — the café is where food is sold, the tent is where prizes are given."},{"q":"(6) rubbish in the ___ near the entrance","accept":["bins","bin","bins."],"why":"'put your rubbish in the bins near the entrance' — plural in the recording, but bin is accepted."}]},{"id":"l3x02","audio":"audio/l3x02.mp3","lead_en":"You will hear a man giving information about a new sports centre. Complete each gap with ONE or TWO words.","lead_zh":"聽一段獨白（新運動中心的說明），完成 6 個空格，每格 1–2 個字。","script":[["M","Good evening. I'm here to tell you about the new Eastfield Sports Centre, which opens to the public next month."],["M","On weekdays the centre opens at half past six in the morning and closes at ten at night. At weekends we open at eight, and we close earlier, at eight in the evening."],["M","Membership costs twenty-five pounds a month for adults; students and people over sixty-five pay fifteen."],["M","The swimming pool is on the ground floor, and the gym is upstairs on the first floor. New members get a free hour with a trainer in their first week."],["M","One thing to remember: the car park is quite small, so we ask people to come by bicycle if they can. There are racks outside the main entrance."],["M","If you'd like to join, the office is open from nine to five, or you can sign up on our website. Thank you."]],"passage":"EASTFIELD SPORTS CENTRE\n\nWeekdays: opens at (1) ___ .\nWeekends: closes at (2) ___ .\nAdult membership: (3) ___ a month.\nThe gym is on the (4) ___ floor.\nNew members get a free hour with a (5) ___ .\nPeople are asked to come by (6) ___ if possible.","items":[{"q":"(1) Weekdays: opens at ___","accept":["6.30","half past six","six thirty","06.30"],"why":"'opens at half past six in the morning'。"},{"q":"(2) Weekends: closes at ___","accept":["8","eight","8.00","eight o'clock"],"why":"'At weekends… we close earlier, at eight in the evening'。"},{"q":"(3) Adult membership: ___ a month","accept":["25","twenty-five","twenty five","25 pounds","£25"],"why":"'Membership costs twenty-five pounds a month for adults'。"},{"q":"(4) The gym is on the ___ floor","accept":["first","1st"],"why":"'the gym is upstairs on the first floor'（游泳池在一樓）。"},{"q":"(5) Free hour with a ___","accept":["trainer","personal trainer"],"why":"'a free hour with a trainer in their first week'。"},{"q":"(6) Asked to come by ___","accept":["bicycle","bike","cycling"],"why":"'we ask people to come by bicycle if they can' — 因為停車場很小。"}]},{"id":"l3x03","audio":"audio/l3x03.mp3","lead_en":"You will hear a woman giving information about volunteering at a community garden. Complete each gap with ONE or TWO words.","lead_zh":"聽一段獨白（社區菜園志工說明），完成 6 個空格，每格 1–2 個字。","script":[["W","Hello everyone, and thank you for coming. I'm Ruth, and I look after the community garden on Mill Road."],["W","We meet every Saturday morning from nine until twelve. In summer we also open on Wednesday evenings, but only if enough people say they're coming."],["W","You don't need to bring tools — we have plenty. But please wear boots, because the ground is wet most of the year."],["W","The vegetables we grow go to the food bank on the high street. Last year we gave away four hundred kilos of potatoes alone."],["W","We ask volunteers to come for at least two hours, and children are welcome if they're with an adult."],["W","If you want to join, put your name on the list by the gate, or call me. My number is on the noticeboard."]],"passage":"COMMUNITY GARDEN, MILL ROAD\n\nVolunteers meet on (1) ___ mornings.\nSaturday start time: (2) ___ .\nBring your own (3) ___ .\nThe vegetables go to the (4) ___ .\nLast year they gave away 400 kilos of (5) ___ .\nChildren must come with an (6) ___ .","items":[{"q":"(1) Volunteers meet on ___ mornings","accept":["Saturday","Saturdays","saturday"],"why":"'We meet every Saturday morning from nine until twelve'。"},{"q":"(2) Start time: ___","accept":["9","nine","9.00","nine o'clock"],"why":"'from nine until twelve'（週三晚間是夏季加開，非常態）。"},{"q":"(3) Bring your own ___","accept":["boots","wellies","wellingtons"],"why":"'please wear boots' — 工具不用帶（we have plenty）。"},{"q":"(4) Vegetables go to the ___","accept":["food bank","foodbank"],"why":"'go to the food bank on the high street'。"},{"q":"(5) Gave away 400 kilos of ___","accept":["potatoes","potato"],"why":"'four hundred kilos of potatoes alone'。"},{"q":"(6) Children must come with an ___","accept":["adult","grown-up","grown up"],"why":"'children are welcome if they're with an adult'。"}]}],"l4":[{"id":"l4x01","audio":"audio/p4.mp3","script":[["M","My guest today is Amara Osei, who is seventeen and has just started a running club for younger children in her town. Amara, why running?"],["W","My brother was a good runner and I wanted to be like him. But there was no club for under-twelves anywhere near us, so I started one."],["M","How did you begin?"],["W","I asked my PE teacher if we could use the school field on Saturdays. She said yes, but only if a teacher stayed. In the end two parents offered to help, so we didn't need her."],["M","How many children come?"],["W","We started with six. Now there are about thirty, and I've had to stop taking new members until we find more helpers."],["M","What's the hardest part?"],["W","Planning. I thought I'd just turn up and run, but you have to think about the slowest child as much as the fastest. Nobody wants to be left behind."],["M","And what about your own running?"],["W","I train four times a week. My times have improved, but I've missed a few competitions because the club takes up my Saturdays."],["M","What would you like to do next?"],["W","I'd like to be a coach one day. Not a famous runner — a coach. I've learned more from watching other people run than from racing."]],"items":[{"q":"Why did Amara start the club?","o":["Her brother asked her to.","There was nothing suitable for younger children.","Her school wanted a new sports club."],"a":1,"why":"'there was no club for under-twelves anywhere near us, so I started one'. Her brother was her inspiration, not the reason."},{"q":"Who helps her run the club?","o":["A PE teacher","Two parents","Her brother"],"a":1,"why":"'two parents offered to help, so we didn't need her' — the teacher gave permission but does not attend."},{"q":"What does Amara say about the number of children?","o":["It has grown faster than she expected.","She has had to stop accepting new ones.","It has stayed the same since the first week."],"a":1,"why":"'I've had to stop taking new members until we find more helpers' — B is what she says now; A is not stated directly."},{"q":"What does she find most difficult?","o":["Planning for children of different abilities","Finding somewhere to train","Getting up early on Saturdays"],"a":0,"why":"'you have to think about the slowest child as much as the fastest' — planning, not facilities or early starts."},{"q":"What has she given up because of the club?","o":["Her own training","Some competitions","Her school work"],"a":1,"why":"'I've missed a few competitions because the club takes up my Saturdays' — she still trains four times a week, so A is wrong."},{"q":"What does she want to do in the future?","o":["Become a famous runner","Become a coach","Start a bigger club"],"a":1,"why":"'I'd like to be a coach one day. Not a famous runner — a coach.' The negative correction is the giveaway."}]},{"id":"l4x02","audio":"audio/l4x02.mp3","lead_en":"You will hear an interview with a young chef called Daniel. For each question, choose the correct answer.","lead_zh":"聽一段訪問（年輕主廚 Daniel），每題選一個正確答案（共 6 題）。","script":[["W","Daniel, you're twenty-three and you already run your own kitchen. Did you always want to cook?"],["M","Not at all. I wanted to be a footballer. I started washing dishes in a restaurant at sixteen because I needed money for boots, and I stayed because the kitchen was the most interesting place I'd ever been."],["W","What did you learn first?"],["M","That speed isn't the same as hurry. The head chef could do everything faster than me, but he never rushed. It took me two years to understand the difference."],["W","You've said your first menu was a disaster."],["M","It was too long. Twelve dishes, and only three of them were good. Now I serve five, and I can tell you why each one is there. That's the difference between a menu and a list."],["W","What's the hardest part of the job?"],["M","Not the hours. It's the moment when a customer sends something back. It still makes me angry for about ten seconds, and then I have to go and ask what was wrong and actually listen to the answer."],["W","Any advice for someone starting now?"],["M","Learn one cuisine properly before you try to be creative. I spent a year on Italian food and it still pays me back every week."]],"items":[{"q":"Why did Daniel first start working in a restaurant?","o":["He wanted to be a chef.","He needed money.","His family owned it."],"a":1,"why":"'I started washing dishes… because I needed money for boots' → 為了錢（買球鞋）。"},{"q":"What did he learn from the head chef?","o":["Speed and hurry are different.","Never ask questions.","Football and cooking are similar."],"a":0,"why":"'speed isn't the same as hurry… he never rushed' → 快不等於慌。"},{"q":"What was wrong with his first menu?","o":["It was too expensive.","It had too many dishes.","It had no fish."],"a":1,"why":"'It was too long. Twelve dishes, and only three of them were good.'"},{"q":"What does he say about a menu?","o":["It should change weekly.","Every dish needs a reason.","It should be short and cheap."],"a":1,"why":"'I can tell you why each one is there. That's the difference between a menu and a list.'"},{"q":"What is the hardest part of his job?","o":["the long hours","customers complaining","training new staff"],"a":1,"why":"'Not the hours. It's the moment when a customer sends something back.'"},{"q":"What advice does he give?","o":["Work in several countries.","Learn one cuisine well first.","Open your own place early."],"a":1,"why":"'Learn one cuisine properly before you try to be creative.'"}]},{"id":"l4x03","audio":"audio/l4x03.mp3","lead_en":"You will hear an interview with a wildlife photographer called Nadia. For each question, choose the correct answer.","lead_zh":"聽一段訪問（生態攝影師 Nadia），每題選一個正確答案（共 6 題）。","script":[["M","Nadia, people imagine wildlife photography is exciting. Is it?"],["W","About one per cent of the time. The rest is waiting, carrying heavy things, and being cold. Last month I sat in a hide for eleven hours to get four minutes of light."],["M","How did you start?"],["W","Badly. I was a geography teacher and I photographed birds at weekends. My first exhibition was in a library, and three people came. One of them was a magazine editor, which was pure luck."],["M","Do you use a lot of equipment?"],["W","Less than people think. One long lens, one short lens, and a lot of patience. The camera I use for most of my work is eight years old."],["M","What's the hardest subject?"],["W","Animals that are doing something unusual. A bird sitting still is easy. A bird catching a fish is luck. I plan for the second one and accept that I'll usually get the first."],["M","And the thing you'd change about the job?"],["W","The travelling. I'm away two hundred days a year, and I have a daughter who is nine. I've started saying no to trips, which nobody warns you is allowed."]],"items":[{"q":"What does Nadia say about wildlife photography?","o":["It is exciting most of the time.","It is mostly boring and uncomfortable.","It is easier than people think."],"a":1,"why":"'About one per cent of the time… the rest is waiting' → 大部分時間在等、又冷又累。"},{"q":"How did her career begin?","o":["She won a competition.","An editor saw her small exhibition.","She studied photography at university."],"a":1,"why":"'My first exhibition was in a library… One of them was a magazine editor' → 是運氣。"},{"q":"What does she say about equipment?","o":["She buys a new camera every year.","She uses less than people expect.","She needs four different lenses."],"a":1,"why":"'Less than people think… The camera I use for most of my work is eight years old.'"},{"q":"What is hardest to photograph?","o":["Animals doing something unusual","Animals that sit still","Birds in flight"],"a":0,"why":"'Animals that are doing something unusual… A bird sitting still is easy.'"},{"q":"What would she change about her job?","o":["the amount of travelling","the low pay","the heavy equipment"],"a":0,"why":"'The travelling. I'm away two hundred days a year…'"},{"q":"What has she started doing differently?","o":["taking fewer trips","working with other photographers","teaching again"],"a":0,"why":"'I've started saying no to trips' → 少接外拍。"}]}],"writing":[{"part":"Part 1","minutes":"about 20 minutes","words":"about 100 words","task_en":"Your English friend Sam has invited you to a party on Saturday, but you cannot go. Write an email to Sam. In your email:","notes":["thank Sam for the invitation","explain why you cannot come","suggest another day to meet","ask what present Sam would like"],"task_zh":"回一封 email 給朋友 Sam：道謝、說明不能去的原因、提議改天見面、問對方想要什麼禮物。約 100 字。","sample":"Hi Sam,\n\nThanks so much for inviting me to your party on Saturday — it was really kind of you to think of me.\n\nUnfortunately I can't come, because my grandparents are visiting from Taichung that weekend and we're all going out for dinner together. I'm really sorry to miss it.\n\nCould we meet the following weekend instead? I'd love to hear how the party went, and I still owe you a coffee from last month.\n\nOne more thing — what present would you like? I was thinking of a book, but tell me if there's something else you'd prefer.\n\nHave a great time on Saturday!\n\nBest wishes,\nSerina","checklist":["四個提示都寫到了嗎？（道謝／原因／改天／禮物）","有開頭稱呼（Hi Sam,）和結尾（Best wishes,）嗎？","原因有具體細節嗎？（只寫 I'm busy 會扣分）","字數 90–110 之間嗎？"]},{"part":"Part 2","minutes":"about 25 minutes","words":"about 100 words","task_en":"Choose ONE of these two tasks. Write your answer in about 100 words.","task_zh":"兩題選一題寫，約 100 字。","options":[{"k":"Article","task":"A magazine for young people is asking readers: What is the best way to spend a free afternoon? Write us an article, saying what you like doing and why."},{"k":"Story","task":"Your English teacher has asked you to write a story for the school magazine. Your story must begin with this sentence: 'As soon as I opened the door, I knew something was wrong.'"}],"sample":"**Article**\n\nThe best free afternoon\n\nIf I have a free afternoon, I go to the sports ground near my house. I take a football and practise shooting for about an hour, then I sit on the grass and read.\n\nWhy is this the best way to spend an afternoon? First, because it costs nothing. Second, because you are outside instead of looking at a screen. When I go home, I feel tired but happy, and I sleep much better that night.\n\nSome people prefer shopping or computer games. For me, a ball, a book and some sunshine are enough. Try it — you will be surprised how long an afternoon can last.\n\n**Story**\n\nAs soon as I opened the door, I knew something was wrong. The kitchen light was on, but nobody was there, and my mother's shoes were lying by the fridge.\n\nI called her name. Nothing. Then I heard a small noise from the garden and saw her, sitting on the step with a torch, trying to fix the tap.\n\n'Don't laugh,' she said. 'I watched a video.'\n\nWe fixed it together in the end, with a wet towel and a lot of advice from me. She still says it was her idea.","checklist":["只寫一題（Article 或 Story），不要兩題都寫","Article 要有明確主題句，Story 要用指定開頭句","至少用一個連接詞（because / although / however / so）","過去式動詞有檢查嗎？（Story 全篇過去式）"]}],"speaking":{"p1":[{"id":"s1a","items":[{"q":"What's your name?","min":6,"model":"My name's Edward. I'm eleven years old and I live in Taipei."},{"q":"Where do you live?","min":10,"model":"I live in Linkou, a town near Taipei. It's quiet, and there's a big park near my home."},{"q":"Tell me about your family.","min":20,"model":"There are four people in my family: my mum, my dad, my older brother and me. My brother is twelve and we play football together at the weekend."},{"q":"What do you usually do at the weekend?","min":20,"model":"On Saturday morning I have football practice. In the afternoon I do my homework, and in the evening we usually watch a film together."},{"q":"Which subject do you enjoy most at school? Why?","min":20,"model":"I enjoy science most because we do experiments, and our teacher explains things clearly. It's never boring."},{"q":"Do you prefer playing sport or watching it? Why?","min":20,"model":"I prefer playing sport because I like being in a team. Watching is fun too, but it's more exciting when you're on the pitch."}]},{"id":"s1b","items":[{"q":"How old are you?","min":6,"model":"I'm ten, and my birthday is in March."},{"q":"What do you do in your free time?","min":15,"model":"In my free time I play basketball with my friends and I read comics. I also like drawing."},{"q":"Tell me about your best friend.","min":20,"model":"My best friend is called Ken. We're in the same class. He's funny and he's really good at maths, so he helps me with my homework."},{"q":"What did you do last weekend?","min":20,"model":"Last weekend I went to my grandparents' house. We had lunch together and then I played chess with my grandad. I lost twice!"},{"q":"Do you like travelling? Why?","min":15,"model":"Yes, I love travelling because I can try new food and see different places. Last summer we went to Japan."},{"q":"What would you like to do when you leave school?","min":15,"model":"I'd like to be an engineer because I enjoy building things. Maybe I'll study in another country."}]}],"p2":[{"id":"s2a","scene":"picnic","hint":"Say what you can see: who the people are, what they are doing, where they are, and how they feel."},{"id":"s2b","scene":"classroom","hint":"Say what you can see: who the people are, what they are doing, where they are, and how they feel."},{"id":"s2c","scene":"market","hint":"Say what you can see: who the people are, what they are doing, where they are, and how they feel."},{"id":"s2d","scene":"football","hint":"Say what you can see: who the people are, what they are doing, where they are, and how they feel."}],"p3":[{"id":"s3a","title":"A class trip","task":"Your class is choosing where to go for a school trip. Talk together about the three ideas and say which one is best.","ideas":["visit a science museum","spend a day at the beach","go to a theme park"],"model":"I think the science museum is the best idea, because we can learn something new and it's cheaper than a theme park. What do you think? … Yes, the beach is fun too, but it might rain. Shall we choose the museum?"},{"id":"s3b","title":"Keeping fit","task":"Your class is making a poster about keeping fit. Talk together about these activities and say which one is best for young people.","ideas":["swimming","cycling to school","dancing","playing ball games"],"model":"In my opinion cycling to school is the best one, because you can do it every day and it's free. Swimming is good for your whole body, though. Which one would you choose?"},{"id":"s3c","title":"A present for a friend","task":"Your friend is moving to another city. Talk together about the best present to buy, and say why.","ideas":["a photo book of your class","a pair of headphones","a football","a new game"],"model":"I'd buy a photo book, because he can look at it and remember us. A game is nice, but he's got lots already. What about you — what would you choose?"}],"p4":[{"id":"s4a","topic":"trips & free time","items":[{"q":"Do you enjoy going on school trips? Why?","model":"Yes, I do, because we don't have lessons and I can talk to my friends all day."},{"q":"What do you usually take with you when you go on a trip?","model":"I usually take some water, a snack and my phone, but we aren't allowed to use phones on the bus."},{"q":"Is it better to travel by bus or by train? Why?","model":"I think the train is better because it's faster and you can walk around."},{"q":"Where would you like to go with your class next year?","model":"I'd like to go to the mountains, because I've never been camping before."}]},{"id":"s4b","topic":"sport & health","items":[{"q":"How often do you do sport?","model":"I play football twice a week and I sometimes go swimming at the weekend."},{"q":"Why do some young people not like sport?","model":"Maybe because they think it's tiring, or they're worried about making mistakes in front of others."},{"q":"Is it important for schools to have sports lessons? Why?","model":"Yes, I think it is, because not everyone can do sport outside school, and it's good for your health."},{"q":"What new sport would you like to try?","model":"I'd like to try climbing, because it looks exciting and you have to think a lot."}]}]},"vocab":[{"id":"vc001","theme":"Clothes","pos":"n","d":3,"w":"dressing gown","zh":["睡袍","浴袍"],"ex":"She put on her ____ and went downstairs for breakfast."},{"id":"vc002","theme":"Clothes","pos":"n","d":3,"w":"rucksack","zh":["背包","後背包"],"ex":"He carried his books in a heavy ____ on his back."},{"id":"vc003","theme":"Clothes","pos":"n","d":3,"w":"sleeve","zh":["袖子"],"ex":"The ____ of my shirt is too long."},{"id":"vc004","theme":"Clothes","pos":"n","d":3,"w":"collar","zh":["衣領","領子"],"ex":"He turned up his ____ because it was cold."},{"id":"vc005","theme":"Clothes","pos":"adj","d":3,"w":"waterproof","zh":["防水的"],"ex":"You need a ____ jacket for walking in the rain."},{"id":"vc006","theme":"Clothes","pos":"n","d":2,"w":"scarf","zh":["圍巾","頭巾"],"ex":"She wore a red ____ around her neck."},{"id":"vc007","theme":"Clothes","pos":"n","d":2,"w":"jumper","zh":["毛衣","針織衫"],"ex":"I need a warm ____ for the winter."},{"id":"vc008","theme":"Clothes","pos":"n","d":2,"w":"sandals","zh":["涼鞋"],"ex":"In summer I wear ____ instead of shoes."},{"id":"vc009","theme":"Clothes","pos":"n","d":2,"w":"gloves","zh":["手套"],"ex":"Don't forget your ____ — it's freezing."},{"id":"vc010","theme":"Clothes","pos":"n","d":2,"w":"trainers","zh":["運動鞋","球鞋"],"ex":"You can't run in those shoes; wear your ____."},{"id":"vc011","theme":"House","pos":"n","d":3,"w":"duvet","zh":["羽絨被","被子"],"ex":"It's cold tonight, so use the thick ____."},{"id":"vc012","theme":"House","pos":"n","d":3,"w":"wardrobe","zh":["衣櫃"],"ex":"Hang your coat in the ____, not on the chair."},{"id":"vc013","theme":"House","pos":"n","d":3,"w":"cushion","zh":["靠墊","抱枕"],"ex":"There's an extra ____ on the sofa if you need it."},{"id":"vc014","theme":"House","pos":"n","d":3,"w":"gate","zh":["大門","柵欄門"],"ex":"Please close the ____ when you leave the garden."},{"id":"vc015","theme":"House","pos":"n","d":2,"w":"curtain","zh":["窗簾"],"ex":"Can you close the ____? The sun is in my eyes."},{"id":"vc016","theme":"House","pos":"n","d":2,"w":"shelf","zh":["架子","層板"],"ex":"Put the books back on the ____."},{"id":"vc017","theme":"House","pos":"n","d":2,"w":"tap","zh":["水龍頭"],"ex":"The ____ in the kitchen is dripping."},{"id":"vc018","theme":"House","pos":"n","d":2,"w":"oven","zh":["烤箱"],"ex":"The cake has to stay in the ____ for forty minutes."},{"id":"vc019","theme":"House","pos":"n","d":2,"w":"cupboard","zh":["櫃子","櫥櫃"],"ex":"The plates are in the ____ above the sink."},{"id":"vc020","theme":"House","pos":"n","d":2,"w":"blanket","zh":["毯子"],"ex":"Take a ____ — it gets cold at night."},{"id":"vc021","theme":"Food","pos":"n","d":3,"w":"aubergine","zh":["茄子"],"ex":"Cut the ____ into slices and fry it."},{"id":"vc022","theme":"Food","pos":"n","d":3,"w":"cabbage","zh":["高麗菜","甘藍"],"ex":"She made a salad with ____ and carrots."},{"id":"vc023","theme":"Food","pos":"n","d":3,"w":"lettuce","zh":["萵苣","生菜"],"ex":"Wash the ____ before you put it in the sandwich."},{"id":"vc024","theme":"Food","pos":"n","d":3,"w":"seafood","zh":["海鮮"],"ex":"This restaurant is famous for its ____."},{"id":"vc025","theme":"Food","pos":"n","d":3,"w":"slice","zh":["薄片","一片"],"ex":"Would you like a ____ of cake?"},{"id":"vc026","theme":"Food","pos":"v","d":3,"w":"boil","zh":["煮","煮沸"],"ex":"____ the eggs for four minutes."},{"id":"vc027","theme":"Food","pos":"v","d":3,"w":"fry","zh":["煎","炒","炸"],"ex":"____ the onions in a little oil."},{"id":"vc028","theme":"Food","pos":"n","d":3,"w":"pepper","zh":["甜椒","胡椒"],"ex":"Add some salt and ____ to the soup."},{"id":"vc029","theme":"Food","pos":"n","d":2,"w":"recipe","zh":["食譜"],"ex":"This is my grandmother's ____ for apple cake."},{"id":"vc030","theme":"Food","pos":"n","d":2,"w":"dessert","zh":["甜點"],"ex":"We had fruit for ____."},{"id":"vc031","theme":"Travel","pos":"n","d":3,"w":"platform","zh":["月台"],"ex":"The train to York leaves from ____ 3."},{"id":"vc032","theme":"Travel","pos":"n","d":3,"w":"pavement","zh":["人行道"],"ex":"Walk on the ____, not in the road."},{"id":"vc033","theme":"Travel","pos":"n","d":3,"w":"roundabout","zh":["圓環","迴轉道"],"ex":"Take the second exit at the ____."},{"id":"vc034","theme":"Travel","pos":"n","d":3,"w":"harbour","zh":["港口","港灣"],"ex":"There were fishing boats in the ____."},{"id":"vc035","theme":"Travel","pos":"n","d":3,"w":"luggage","zh":["行李"],"ex":"You can leave your ____ at the hotel."},{"id":"vc036","theme":"Travel","pos":"n","d":3,"w":"return ticket","zh":["來回票"],"ex":"I'd like a ____ to Bristol, please."},{"id":"vc037","theme":"Travel","pos":"n","d":3,"w":"timetable","zh":["時刻表"],"ex":"Check the ____ to see when the next bus is."},{"id":"vc038","theme":"Travel","pos":"n","d":3,"w":"petrol","zh":["汽油"],"ex":"We need to stop for ____ before the motorway."},{"id":"vc039","theme":"Travel","pos":"n","d":3,"w":"passenger","zh":["乘客"],"ex":"Every ____ must wear a seat belt."},{"id":"vc040","theme":"Travel","pos":"n","d":2,"w":"ferry","zh":["渡輪"],"ex":"We took the ____ across to the island."},{"id":"vc041","theme":"Weather","pos":"adj","d":3,"w":"foggy","zh":["有霧的"],"ex":"It was so ____ that we couldn't see the road."},{"id":"vc042","theme":"Weather","pos":"adj","d":3,"w":"humid","zh":["潮濕的","悶熱的"],"ex":"It's very ____ today — I can't stop sweating."},{"id":"vc043","theme":"Weather","pos":"n","d":3,"w":"thunder","zh":["雷","雷聲"],"ex":"The dog hides under the bed when there's ____."},{"id":"vc044","theme":"Weather","pos":"n","d":3,"w":"frost","zh":["霜"],"ex":"There was ____ on the car this morning."},{"id":"vc045","theme":"Weather","pos":"n","d":3,"w":"breeze","zh":["微風"],"ex":"A cool ____ came off the sea."},{"id":"vc046","theme":"Weather","pos":"n","d":3,"w":"heatwave","zh":["熱浪"],"ex":"During the ____, nobody went out at midday."},{"id":"vc047","theme":"Weather","pos":"adj","d":3,"w":"icy","zh":["結冰的","冰冷的"],"ex":"The roads are ____, so drive slowly."},{"id":"vc048","theme":"Weather","pos":"n","d":3,"w":"forecast","zh":["天氣預報"],"ex":"The ____ says it will rain tomorrow."},{"id":"vc049","theme":"Weather","pos":"n","d":3,"w":"shower","zh":["陣雨"],"ex":"Take an umbrella — there may be a ____ later."},{"id":"vc050","theme":"Weather","pos":"n","d":2,"w":"temperature","zh":["溫度","氣溫"],"ex":"The ____ dropped to two degrees last night."},{"id":"vc051","theme":"Work","pos":"n","d":3,"w":"salary","zh":["薪水","薪資"],"ex":"He earns a good ____ but works very long hours."},{"id":"vc052","theme":"Work","pos":"n","d":3,"w":"colleague","zh":["同事"],"ex":"My ____ helped me finish the report."},{"id":"vc053","theme":"Work","pos":"n","d":3,"w":"overtime","zh":["加班"],"ex":"She worked ____ all week to finish the project."},{"id":"vc054","theme":"Work","pos":"v","d":3,"w":"apply","zh":["申請","應徵"],"ex":"I want to ____ for the job in the newspaper."},{"id":"vc055","theme":"Work","pos":"n","d":3,"w":"employee","zh":["員工","雇員"],"ex":"Every ____ gets four weeks' holiday."},{"id":"vc056","theme":"Work","pos":"n","d":3,"w":"employer","zh":["雇主"],"ex":"My ____ pays for my train ticket."},{"id":"vc057","theme":"Work","pos":"n","d":3,"w":"promotion","zh":["升遷","晉升"],"ex":"He got a ____ after two years in the company."},{"id":"vc058","theme":"Work","pos":"v","d":3,"w":"resign","zh":["辭職"],"ex":"She decided to ____ and start her own business."},{"id":"vc059","theme":"Work","pos":"adj","d":3,"w":"part-time","zh":["兼職的"],"ex":"He has a ____ job in a bookshop."},{"id":"vc060","theme":"Work","pos":"n","d":2,"w":"interview","zh":["面試","訪談"],"ex":"I have a job ____ on Monday morning."},{"id":"vc061","theme":"Shopping","pos":"n","d":3,"w":"receipt","zh":["收據","發票"],"ex":"Keep the ____ in case you want to change it."},{"id":"vc062","theme":"Shopping","pos":"n","d":3,"w":"refund","zh":["退款"],"ex":"I asked for a ____ because the shirt was too small."},{"id":"vc063","theme":"Shopping","pos":"n","d":3,"w":"bargain","zh":["便宜貨","划算的交易"],"ex":"At that price, it's a real ____."},{"id":"vc064","theme":"Shopping","pos":"n","d":3,"w":"changing room","zh":["試衣間"],"ex":"The ____ are at the back of the shop."},{"id":"vc065","theme":"Shopping","pos":"n","d":3,"w":"discount","zh":["折扣"],"ex":"Students get a ten per cent ____."},{"id":"vc066","theme":"Shopping","pos":"n","d":3,"w":"trolley","zh":["推車","購物車"],"ex":"Get a ____ — we need a lot of things."},{"id":"vc067","theme":"Shopping","pos":"n","d":2,"w":"queue","zh":["隊伍","排隊"],"ex":"There was a long ____ at the checkout."},{"id":"vc068","theme":"Shopping","pos":"n","d":2,"w":"sale","zh":["特價","拍賣"],"ex":"I bought this coat in the ____."},{"id":"vc069","theme":"Shopping","pos":"adj","d":2,"w":"expensive","zh":["昂貴的"],"ex":"That restaurant is too ____ for us."},{"id":"vc070","theme":"Shopping","pos":"n","d":2,"w":"cash","zh":["現金"],"ex":"Do you take ____ or only cards?"},{"id":"vc071","theme":"Feelings","pos":"adj","d":3,"w":"jealous","zh":["嫉妒的","吃醋的"],"ex":"He was ____ of his brother's new bike."},{"id":"vc072","theme":"Feelings","pos":"adj","d":3,"w":"embarrassed","zh":["尷尬的","不好意思的"],"ex":"She felt ____ when she forgot his name."},{"id":"vc073","theme":"Feelings","pos":"adj","d":3,"w":"relieved","zh":["鬆一口氣的"],"ex":"I was ____ when the exam was over."},{"id":"vc074","theme":"Feelings","pos":"adj","d":3,"w":"annoyed","zh":["生氣的","惱怒的"],"ex":"My dad was ____ because I came home late."},{"id":"vc075","theme":"Feelings","pos":"adj","d":3,"w":"confident","zh":["有自信的"],"ex":"She's ____ that she will pass the test."},{"id":"vc076","theme":"Feelings","pos":"adj","d":3,"w":"disappointed","zh":["失望的"],"ex":"We were ____ that the concert was cancelled."},{"id":"vc077","theme":"Feelings","pos":"adj","d":3,"w":"grateful","zh":["感激的"],"ex":"I'm really ____ for all your help."},{"id":"vc078","theme":"Feelings","pos":"adj","d":3,"w":"lonely","zh":["孤單的","寂寞的"],"ex":"He felt ____ after his friends moved away."},{"id":"vc079","theme":"Feelings","pos":"adj","d":2,"w":"nervous","zh":["緊張的"],"ex":"I always feel ____ before a match."},{"id":"vc080","theme":"Feelings","pos":"adj","d":2,"w":"proud","zh":["驕傲的","自豪的"],"ex":"Her parents were ____ of her results."},{"id":"vc081","theme":"Sport","pos":"n","d":3,"w":"goalkeeper","zh":["守門員"],"ex":"Their ____ saved three shots in the second half."},{"id":"vc082","theme":"Sport","pos":"n","d":3,"w":"referee","zh":["裁判"],"ex":"The ____ gave a penalty in the last minute."},{"id":"vc083","theme":"Sport","pos":"n","d":3,"w":"racket","zh":["球拍"],"ex":"I left my tennis ____ in the changing room."},{"id":"vc084","theme":"Sport","pos":"n","d":3,"w":"championship","zh":["錦標賽","冠軍賽"],"ex":"Our school won the ____ last year."},{"id":"vc085","theme":"Sport","pos":"n","d":3,"w":"coach","zh":["教練"],"ex":"The ____ told us to run faster."},{"id":"vc086","theme":"Sport","pos":"n","d":3,"w":"tournament","zh":["比賽","錦標賽"],"ex":"He's playing in a tennis ____ this weekend."},{"id":"vc087","theme":"Sport","pos":"n","d":3,"w":"track","zh":["跑道"],"ex":"She runs around the ____ every morning."},{"id":"vc088","theme":"Sport","pos":"n","d":3,"w":"warm up","zh":["暖身","熱身"],"ex":"You should always ____ before you swim."},{"id":"vc089","theme":"Sport","pos":"n","d":2,"w":"stadium","zh":["體育場","球場"],"ex":"The match was played in a huge ____."},{"id":"vc090","theme":"Sport","pos":"v","d":2,"w":"score","zh":["得分"],"ex":"He ____ two goals in the first half."},{"id":"vc091","theme":"Education","pos":"n","d":3,"w":"term","zh":["學期"],"ex":"The new ____ starts in September."},{"id":"vc092","theme":"Education","pos":"n","d":3,"w":"diploma","zh":["文憑","畢業證書"],"ex":"She has a ____ in engineering."},{"id":"vc093","theme":"Education","pos":"n","d":3,"w":"pupil","zh":["學生","小學生"],"ex":"There are thirty ____ in the class."},{"id":"vc094","theme":"Education","pos":"v","d":3,"w":"revise","zh":["複習","溫習"],"ex":"I need to ____ for the history test."},{"id":"vc095","theme":"Education","pos":"n","d":3,"w":"lecture","zh":["講座","授課"],"ex":"We had a ____ on volcanoes this morning."},{"id":"vc096","theme":"Education","pos":"n","d":3,"w":"uniform","zh":["制服"],"ex":"We have to wear a ____ at school."},{"id":"vc097","theme":"Education","pos":"n","d":3,"w":"primary school","zh":["小學"],"ex":"My brother still goes to ____."},{"id":"vc098","theme":"Education","pos":"n","d":2,"w":"essay","zh":["作文","論文"],"ex":"I have to write an ____ about my town."},{"id":"vc099","theme":"Education","pos":"n","d":2,"w":"exam","zh":["考試"],"ex":"The ____ is on Friday morning."},{"id":"vc100","theme":"Education","pos":"n","d":2,"w":"break","zh":["休息時間"],"ex":"We play football during the lunch ____."},{"id":"vc101","theme":"Technology","pos":"n","d":3,"w":"password","zh":["密碼"],"ex":"I can't log in — I've forgotten my ____."},{"id":"vc102","theme":"Technology","pos":"v","d":3,"w":"upload","zh":["上傳"],"ex":"It takes a while to ____ a video."},{"id":"vc103","theme":"Technology","pos":"v","d":3,"w":"download","zh":["下載"],"ex":"You can ____ the app for free."},{"id":"vc104","theme":"Technology","pos":"v","d":3,"w":"attach","zh":["附上","夾帶"],"ex":"Please ____ the photo to your email."},{"id":"vc105","theme":"Technology","pos":"n","d":3,"w":"signal","zh":["訊號"],"ex":"There's no ____ in the basement."},{"id":"vc106","theme":"Technology","pos":"n","d":3,"w":"software","zh":["軟體"],"ex":"The ____ needs updating."},{"id":"vc107","theme":"Technology","pos":"n","d":3,"w":"charger","zh":["充電器"],"ex":"Can I borrow your phone ____?"},{"id":"vc108","theme":"Technology","pos":"adj","d":3,"w":"wireless","zh":["無線的"],"ex":"The hotel has free ____ internet."},{"id":"vc109","theme":"Technology","pos":"n","d":2,"w":"keyboard","zh":["鍵盤"],"ex":"My ____ is dirty and some keys don't work."},{"id":"vc110","theme":"Technology","pos":"v","d":3,"w":"scroll","zh":["捲動","滑動"],"ex":"____ down to see the rest of the page."},{"id":"vc111","theme":"Health","pos":"n","d":3,"w":"appointment","zh":["預約","約診"],"ex":"I have an ____ with the dentist at four."},{"id":"vc112","theme":"Health","pos":"n","d":3,"w":"prescription","zh":["處方","處方箋"],"ex":"The doctor gave me a ____ for some pills."},{"id":"vc113","theme":"Health","pos":"n","d":3,"w":"symptom","zh":["症狀"],"ex":"A high temperature is the first ____ of the illness."},{"id":"vc114","theme":"Health","pos":"n","d":3,"w":"injection","zh":["注射","打針"],"ex":"The nurse gave me an ____ in my arm."},{"id":"vc115","theme":"Health","pos":"n","d":3,"w":"injury","zh":["受傷","傷口"],"ex":"He missed the match because of a knee ____."},{"id":"vc116","theme":"Health","pos":"v","d":3,"w":"cure","zh":["治療","治好"],"ex":"This medicine can ____ a bad cough."},{"id":"vc117","theme":"Health","pos":"n","d":3,"w":"chemist","zh":["藥局","藥劑師"],"ex":"You can buy it at the ____ on the corner."},{"id":"vc118","theme":"Health","pos":"n","d":2,"w":"medicine","zh":["藥"],"ex":"Take this ____ twice a day."},{"id":"vc119","theme":"Health","pos":"n","d":2,"w":"cough","zh":["咳嗽"],"ex":"I've had a bad ____ all week."},{"id":"vc120","theme":"Health","pos":"v","d":2,"w":"hurt","zh":["痛","受傷"],"ex":"My leg ____ when I run."},{"id":"vc121","theme":"Environment","pos":"n","d":3,"w":"pollution","zh":["汙染"],"ex":"There's too much ____ in big cities."},{"id":"vc122","theme":"Environment","pos":"n","d":3,"w":"litter","zh":["垃圾（亂丟的）"],"ex":"Please don't drop ____ in the park."},{"id":"vc123","theme":"Environment","pos":"v","d":3,"w":"recycle","zh":["回收"],"ex":"We ____ paper and glass at home."},{"id":"vc124","theme":"Environment","pos":"n","d":3,"w":"countryside","zh":["鄉下","郊外"],"ex":"We spent the weekend in the ____."},{"id":"vc125","theme":"Environment","pos":"n","d":3,"w":"waterfall","zh":["瀑布"],"ex":"The ____ is twenty metres high."},{"id":"vc126","theme":"Environment","pos":"n","d":3,"w":"jungle","zh":["叢林","熱帶雨林"],"ex":"They walked through the ____ for three days."},{"id":"vc127","theme":"Environment","pos":"n","d":3,"w":"desert","zh":["沙漠"],"ex":"It hardly ever rains in the ____."},{"id":"vc128","theme":"Environment","pos":"n","d":3,"w":"coast","zh":["海岸"],"ex":"We drove along the ____ to the next town."},{"id":"vc129","theme":"Environment","pos":"n","d":3,"w":"wood","zh":["森林","樹林"],"ex":"We picked mushrooms in the ____."},{"id":"vc130","theme":"Environment","pos":"n","d":2,"w":"path","zh":["小徑","步道"],"ex":"Follow the ____ to the beach."},{"id":"vc131","theme":"Entertainment","pos":"n","d":3,"w":"subtitles","zh":["字幕"],"ex":"The film is in French with English ____."},{"id":"vc132","theme":"Entertainment","pos":"n","d":3,"w":"documentary","zh":["紀錄片"],"ex":"We watched a ____ about wild animals."},{"id":"vc133","theme":"Entertainment","pos":"n","d":3,"w":"audience","zh":["觀眾"],"ex":"The ____ clapped for five minutes."},{"id":"vc134","theme":"Entertainment","pos":"v","d":3,"w":"rehearse","zh":["排練"],"ex":"The band ____ every Thursday evening."},{"id":"vc135","theme":"Entertainment","pos":"n","d":3,"w":"advertisement","zh":["廣告"],"ex":"There was an ____ for the new phone on TV."},{"id":"vc136","theme":"Entertainment","pos":"v","d":3,"w":"broadcast","zh":["播出","廣播"],"ex":"The match will be ____ live on Saturday."},{"id":"vc137","theme":"Entertainment","pos":"n","d":3,"w":"stage","zh":["舞台"],"ex":"She walked onto the ____ and started to sing."},{"id":"vc138","theme":"Entertainment","pos":"n","d":3,"w":"review","zh":["評論","影評"],"ex":"The film got a good ____ in the newspaper."},{"id":"vc139","theme":"Entertainment","pos":"n","d":2,"w":"channel","zh":["頻道"],"ex":"Change the ____ — I don't like this programme."},{"id":"vc140","theme":"Entertainment","pos":"n","d":2,"w":"concert","zh":["音樂會","演唱會"],"ex":"We're going to a ____ on Friday night."},{"id":"vc141","theme":"Language","pos":"v","d":3,"w":"translate","zh":["翻譯"],"ex":"Can you ____ this sentence into Chinese?"},{"id":"vc142","theme":"Language","pos":"n","d":3,"w":"punctuation","zh":["標點符號"],"ex":"Your writing is good, but check the ____."},{"id":"vc143","theme":"Language","pos":"n","d":3,"w":"paragraph","zh":["段落"],"ex":"Write a short ____ about your family."},{"id":"vc144","theme":"Language","pos":"n","d":3,"w":"caption","zh":["圖片說明","字幕"],"ex":"The ____ under the photo explains what it shows."},{"id":"vc145","theme":"Language","pos":"n","d":3,"w":"signature","zh":["簽名"],"ex":"The teacher needs your parents' ____."},{"id":"vc146","theme":"Language","pos":"n","d":3,"w":"envelope","zh":["信封"],"ex":"Put the letter in an ____ and post it."},{"id":"vc147","theme":"Language","pos":"n","d":3,"w":"notice","zh":["公告","通知"],"ex":"There's a ____ on the door about the water."},{"id":"vc148","theme":"Language","pos":"n","d":2,"w":"spelling","zh":["拼字","拼寫"],"ex":"Check the ____ of difficult words."},{"id":"vc149","theme":"Language","pos":"n","d":2,"w":"form","zh":["表格"],"ex":"Please fill in this ____ with your name and address."},{"id":"vc150","theme":"Language","pos":"n","d":2,"w":"passport","zh":["護照"],"ex":"Don't forget your ____ at the airport."}]};
var RD=BANK.r1,IDX={};
(function(){
  function add(id,sec,part,q,opts,kind,ans,why,notice){
    IDX[id]={id:id,sec:sec,part:part,q:q,opts:opts||null,kind:kind,ans:ans,why:why,notice:notice||null};
  }
  BANK.r1.forEach(function(it){ add(it.id,'reading','Part 1',it.q,it.o,'mc',it.a,it.why,it.notice); });
  BANK.r2.forEach(function(s){ s.people.forEach(function(pe,i){
    add(s.id+'_'+i,'reading','Part 2',pe.name+' \u2014 '+pe.desc,
        s.options.map(function(o){return o.k+'. '+o.txt;}),'letter',s.answer[i],s.why[i]); }); });
  ['r3','r4','r5','r6'].forEach(function(k){
    BANK[k].forEach(function(s){
      if(k==='r4'){ s.answer.forEach(function(a,i){
        add(s.id+'_'+i,'reading','Part 4','Gap ('+(i+1)+')',s.sentences.map(function(o){return o.k+'. '+o.txt;}),
            'letter',a,s.why[i]); }); }
      else if(k==='r6'){ s.items.forEach(function(it,i){
        add(s.id+'_'+i,'reading','Part 6',it.q,null,'word',it.accept,it.why); }); }
      else { s.items.forEach(function(it,i){
        add(s.id+'_'+i,'reading',(k==='r3'?'Part 3':k==='r5'?'Part 5':'Part 3'),it.q,it.o,'mc',it.a,it.why); }); }
    });
  });
  BANK.l1.concat(BANK.l2).forEach(function(g,gi){
    add(g.id,'listening',gi<BANK.l1.length?'Part 1':'Part 2',g.q,g.o,'mc',g.a,g.why); });
  BANK.l3.forEach(function(s){ s.items.forEach(function(it,i){
    add(s.id+'_'+i,'listening','Part 3',it.q,null,'word',it.accept,it.why); }); });
  BANK.l4.forEach(function(s){ s.items.forEach(function(it,i){
    add(s.id+'_'+i,'listening','Part 4',it.q,it.o,'mc',it.a,it.why); }); });

  /* 單字：Part 1 英翻中（word）、Part 2 例句四選一（mc） */
  function vhash(str){ var h=0; for(var i=0;i<str.length;i++){ h=(h*31+str.charCodeAt(i))>>>0; } return h; }
  function vopts(v){
    var rnd=mulberry32(vhash(v.id)+7);
    var same=BANK.vocab.filter(function(x){ return x.id!==v.id && x.pos===v.pos && x.theme===v.theme; });
    var near=BANK.vocab.filter(function(x){ return x.id!==v.id && x.pos===v.pos && x.theme!==v.theme; });
    near.sort(function(){ return rnd()-0.5; });
    var out=[], used={}; used[v.w]=1;
    same.concat(near).forEach(function(x){ if(out.length<3 && !used[x.w]){ used[x.w]=1; out.push(x.w); } });
    var box=out.concat([v.w]);
    for(var i=box.length-1;i>0;i--){ var j=Math.floor(rnd()*(i+1)); var t=box[i]; box[i]=box[j]; box[j]=t; }
    return box;
  }
  BANK.vocab.forEach(function(v){
    var ex=String(v.ex).split('____').join('____');
    add('v1_'+v.id,'vocab','Part 1',v.w,null,'word',v.zh,v.theme+' · 例：'+v.ex.replace('____',v.w));
    var o=vopts(v);
    add('v2_'+v.id,'vocab','Part 2',ex,o,'mc',o.indexOf(v.w),'中文：'+v.zh.join('、'));
  });
})();

/* ---------- 抽題 ---------- */
var SEEN_KEY='pet_exam_seen_v1', SEED_KEY='pet_exam_seed_v1', STORE='pet_exam_v2';
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function loadSeen(){ try{return JSON.parse(localStorage.getItem(SEEN_KEY)||'{}');}catch(e){return {};} }
function saveSeen(o){ try{localStorage.setItem(SEEN_KEY,JSON.stringify(o));}catch(e){} }
function pickOne(arr,rnd,seen){
  var best=arr.map(function(x){return {x:x,c:seen[x.id]||0};});
  var min=Math.min.apply(null,best.map(function(b){return b.c;}));
  var pool=best.filter(function(b){return b.c===min;}).map(function(b){return b.x;});
  return pool[Math.floor(rnd()*pool.length)];
}
function pickN(arr,n,rnd,seen){
  var copy=arr.slice(), out=[];
  while(out.length<n && copy.length){
    var p=pickOne(copy,rnd,seen);
    out.push(p); copy=copy.filter(function(x){return x.id!==p.id;});
  }
  return out;
}
function pickVocab(n,rnd,seen,exclude){
  var ex={}; (exclude||[]).forEach(function(id){ ex[id]=1; });
  var themes=[], byT={};
  BANK.vocab.forEach(function(v){
    if(ex[v.id]) return;
    if(!byT[v.theme]){ byT[v.theme]=[]; themes.push(v.theme); }
    byT[v.theme].push(v);
  });
  if(!themes.length) return [];
  var st=Math.floor(rnd()*themes.length);
  themes=themes.slice(st).concat(themes.slice(0,st));
  var out=[];
  while(out.length<n){
    var added=false;
    for(var i=0;i<themes.length && out.length<n;i++){
      var pool=byT[themes[i]]; if(!pool||!pool.length) continue;
      pool.sort(function(a,b){ return ((seen[a.id]||0)-(seen[b.id]||0)) || (b.d-a.d) || (a.id<b.id?-1:1); });
      out.push(pool.shift().id); added=true;
    }
    if(!added) break;
  }
  return out;
}
function drawPaper(seed){
  var rnd=mulberry32(seed), seen=loadSeen();
  var p={seed:seed,
    r1:pickN(BANK.r1,5,rnd,seen).map(function(x){return x.id;}),
    r2:pickOne(BANK.r2,rnd,seen).id,
    r3:pickOne(BANK.r3,rnd,seen).id,
    r4:pickOne(BANK.r4,rnd,seen).id,
    r5:pickOne(BANK.r5,rnd,seen).id,
    r6:pickOne(BANK.r6,rnd,seen).id,
    l1:pickN(BANK.l1,7,rnd,seen).map(function(x){return x.id;}),
    l2:pickN(BANK.l2,6,rnd,seen).map(function(x){return x.id;}),
    l3:pickOne(BANK.l3,rnd,seen).id,
    l4:pickOne(BANK.l4,rnd,seen).id,
    sp1:pickOne(BANK.speaking.p1,rnd,seen).id,
    sp2:pickOne(BANK.speaking.p2,rnd,seen).id,
    sp3:pickOne(BANK.speaking.p3,rnd,seen).id,
    sp4:pickOne(BANK.speaking.p4,rnd,seen).id};
  p.v1=pickVocab(10,rnd,seen,[]);
  p.v2=pickVocab(10,rnd,seen,p.v1);
  return p;
}
function bumpSeen(p){
  var s=loadSeen();
  p.r1.concat(p.l1,p.l2,p.v1||[],p.v2||[]).forEach(function(id){ s[id]=(s[id]||0)+1; });
  [p.r2,p.r3,p.r4,p.r5,p.r6,p.l3,p.l4,p.sp1,p.sp2,p.sp3,p.sp4].forEach(function(id){ s[id]=(s[id]||0)+1; });
  saveSeen(s);
}
function findSet(k,id){ for(var i=0;i<BANK[k].length;i++){ if(BANK[k][i].id===id) return BANK[k][i]; } return null; }
function findItem(k,id){ for(var i=0;i<BANK[k].length;i++){ if(BANK[k][i].id===id) return BANK[k][i]; } return null; }

/* ---------- 狀態 ---------- */
var S={seed:0,paper:null,answers:{},submitted:{reading:false,listening:false,speaking:false,vocab:false},startedAt:{},writing:{},sp:{p1:{},p2:'',p3:'',p4:{}},reveal:{reading:false,listening:false,vocab:false}};
(function(){
  var raw=null; try{raw=JSON.parse(localStorage.getItem(STORE)||'null');}catch(e){}
  var seed=parseInt(localStorage.getItem(SEED_KEY)||'1',10)||1;
  if(raw){ S=Object.assign(S,raw); if(S.paper){ S.paper=drawPaper(S.paper.seed); return; } }
  S.paper=drawPaper(seed);
})();
function save(){ try{localStorage.setItem(STORE,JSON.stringify({seed:S.paper.seed,answers:S.answers,submitted:S.submitted,startedAt:S.startedAt,writing:S.writing,sp:S.sp})); localStorage.setItem(SEED_KEY,String(S.paper.seed));}catch(e){} }
function newPaper(){
  var seed=parseInt(localStorage.getItem(SEED_KEY)||'1',10)+1;
  localStorage.setItem(SEED_KEY,String(seed));
  bumpSeen(S.paper);
  S.paper=drawPaper(seed); S.answers={}; S.submitted={reading:false,listening:false,speaking:false,vocab:false}; S.sp={p1:{},p2:'',p3:'',p4:{}};
  S.startedAt={}; S.reveal={reading:false,listening:false,vocab:false};
  buildOrder();
  save();
}
var ORDER={reading:[],listening:[],vocab:[]};
function buildOrder(){
  var p=S.paper;
  ORDER.reading=p.r1.slice();
  p.r2_=findSet('r2',p.r2); p.r2_.people.forEach(function(_,i){ ORDER.reading.push(p.r2+'_'+i); });
  ['r3','r4','r5','r6'].forEach(function(k){
    var s=findSet(k,p[k]);
    s.items? s.items.forEach(function(_,i){ ORDER.reading.push(p[k]+'_'+i); })
           : s.answer.forEach(function(_,i){ ORDER.reading.push(p[k]+'_'+i); });
  });
  ORDER.listening=p.l1.concat(p.l2);
  findSet('l3',p.l3).items.forEach(function(_,i){ ORDER.listening.push(p.l3+'_'+i); });
  findSet('l4',p.l4).items.forEach(function(_,i){ ORDER.listening.push(p.l4+'_'+i); });
  ORDER.vocab=(p.v1||[]).map(function(id){return 'v1_'+id;}).concat((p.v2||[]).map(function(id){return 'v2_'+id;}));
}
buildOrder();

function norm(s){ return String(s||'').toLowerCase().trim().replace(/[\u2019']/g,"'").replace(/[.,!?;:"\u201c\u201d()\u3002\uff0c\uff1b\uff1a\uff01\uff1f\u3001\u300a\u300b\uff08\uff09\uff0e\u00b7~\-\/]/g,'').replace(/\s+/g,''); }
function letter(i){ return 'ABCDEFGH'[i]; }
function checkVal(id,v){
  var Q=IDX[id]; if(!Q) return false;
  if(v===undefined||v===null||v==='') return false;
  if(Q.kind==='word') return Q.ans.some(function(a){ return norm(a)===norm(v); });
  return Number(v)===Q.ans;
}
function ansText(id,v){
  var Q=IDX[id];
  if(v===undefined||v===null||v==='') return '\uff08\u672a\u4f5c\u7b54\uff09';
  if(!Q) return String(v);
  if(Q.kind==='mc') return (Q.opts&&Q.opts[v]!==undefined)? letter(Number(v))+'. '+Q.opts[v] : letter(Number(v));
  if(Q.kind==='letter') return (Q.opts&&Q.opts[v]!==undefined)? Q.opts[v] : letter(Number(v));
  return String(v);
}
function keyText(id){
  var Q=IDX[id]; if(!Q) return '';
  if(Q.kind==='word') return Q.ans.join(' / ');
  if(Q.kind==='letter') return (Q.opts&&Q.opts[Q.ans]!==undefined)? Q.opts[Q.ans] : letter(Q.ans);
  return letter(Q.ans)+(Q.opts&&Q.opts[Q.ans]!==undefined? '. '+Q.opts[Q.ans]:'');
}
function esc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function paras(s){ return esc(s).split('\n\n').map(function(p){ return '<p>'+p.replace(/\n/g,'<br>')+'</p>'; }).join(''); }

function setIdOf(id){ var i=id.indexOf('_'); return i>0? id.slice(0,i) : id; }
function scriptHtml(sc){ return '<p>'+sc.map(function(x){ return '<b>'+esc(x[0])+':</b> '+esc(x[1]); }).join('<br>')+'</p>'; }
function findSrc(sid){
  var i,s;
  for(i=0;i<BANK.r1.length;i++){ if(BANK.r1[i].id===sid) return {label:'Part 1 \u00b7 \u77ed\u8a0a\u606f',html:paras(BANK.r1[i].notice||'')}; }
  for(i=0;i<BANK.r2.length;i++){ s=BANK.r2[i]; if(s.id===sid) return {label:'Part 2 \u00b7 \u914d\u5c0d',html:paras(s.title||'')+'<p><b>People</b></p>'+s.people.map(function(x){return '<p>'+esc(x.name)+' \u2014 '+esc(x.desc)+'</p>';}).join('')+'<p><b>Options</b></p>'+s.options.map(function(o){return '<p>'+esc(o.k)+'. '+esc(o.txt)+'</p>';}).join('')}; }
  for(i=0;i<BANK.r3.length;i++){ s=BANK.r3[i]; if(s.id===sid) return {label:'Part 3 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.r4.length;i++){ s=BANK.r4[i]; if(s.id===sid) return {label:'Part 4 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)+'<p><b>Sentences</b></p>'+s.sentences.map(function(o){return '<p>'+esc(o.k)+'. '+esc(o.txt)+'</p>';}).join('')}; }
  for(i=0;i<BANK.r5.length;i++){ s=BANK.r5[i]; if(s.id===sid) return {label:'Part 5 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.r6.length;i++){ s=BANK.r6[i]; if(s.id===sid) return {label:'Part 6 \u00b7 '+(s.title||''),html:paras((s.title?s.title+'\n\n':'')+s.passage)}; }
  for(i=0;i<BANK.l1.length;i++){ s=BANK.l1[i]; if(s.id===sid) return {label:'Part 1 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  for(i=0;i<BANK.l2.length;i++){ s=BANK.l2[i]; if(s.id===sid) return {label:'Part 2 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  for(i=0;i<BANK.l3.length;i++){ s=BANK.l3[i]; if(s.id===sid) return {label:'Part 3 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)+paras(s.passage||'')}; }
  for(i=0;i<BANK.l4.length;i++){ s=BANK.l4[i]; if(s.id===sid) return {label:'Part 4 \u00b7 \u9010\u5b57\u7a3f',html:scriptHtml(s.script)}; }
  return null;
}
function optsHtml(id,v){
  var Q=IDX[id]; if(!Q||!Q.opts) return '';
  if(Q.kind==='word') return '<div class="opts"><span class="muted">\u63a5\u53d7\u7b54\u6848\uff1a'+esc(Q.ans.join(' / '))+'</span></div>';
  if(Q.kind!=='mc') return '';
  return '<div class="opts">'+Q.opts.map(function(o,i){
    var cls=(i===Q.ans)?' ca':(Number(v)===i?' wa':'');
    return '<div class="opt'+cls+'">'+esc(letter(i))+'. '+esc(o)+'</div>'; }).join('')+'</div>';
}


/* ---------- 作答紀錄 ---------- */
var LOGKEY='pet_exam_log_v2';
function loadLog(){ try{var a=JSON.parse(localStorage.getItem(LOGKEY)||'[]');return Array.isArray(a)?a:[];}catch(e){return [];} }
function saveLog(a){ try{localStorage.setItem(LOGKEY,JSON.stringify(a.slice(0,300)));}catch(e){} }
function recordAttempt(sec){
  var answers={},score=0,ids=ORDER[sec].slice();
  ids.forEach(function(id){ var v=S.answers[id]; if(v!==undefined&&v!==null&&v!==''){ answers[id]=v; } if(checkVal(id,v)) score++; });
  var st=S.startedAt[sec];
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:sec,score:score,total:ids.length,dur:st?Math.round((Date.now()-st)/1000):null,ids:ids,answers:answers,seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  return rec;
}
function recordWriting(part,text){
  var words=(String(text||'').trim().match(/\S+/g)||[]).length;
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:'writing',part:part,words:words,text:text,score:null,total:null,seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  pingDone('writing',null,null,words+' 字');
  return rec;
}
function band(s,total,sec){
  var r=s/total;
  if(sec==='vocab'){
    if(r>=.9) return '很熟';
    if(r>=.7) return '大致記住';
    if(r>=.5) return '一半一半';
    return '要再加强';
  }
  if(sec==='listening'){
    if(r>=.92) return '160+ (B2 \u7a0b\u5ea6)';
    if(r>=.76) return '150\u2013159 (Pass)';
    if(r>=.64) return '140\u2013149 (Pass \u908a\u7de3)';
    if(r>=.48) return '130\u2013139 (A2)';
    return '130 \u4ee5\u4e0b';
  }
  if(r>=.93) return '160+ (B2 \u7a0b\u5ea6, Grade A/Merit)';
  if(r>=.81) return '153\u2013159 (Pass)';
  if(r>=.70) return '140\u2013152 (Pass \u908a\u7de3)';
  if(r>=.55) return '130\u2013139 (A2)';
  return '130 \u4ee5\u4e0b';
}

/* ---------- 畫面 ---------- */
var view='home', ATT=null, WONLY=false, timerId=null;
var PING_TOPIC='pet-serina-7h3k9x';
function toast(msg){
  var t=document.getElementById('toast');
  if(!t){ t=document.createElement('div'); t.id='toast'; document.body.appendChild(t); }
  t.textContent=msg; t.classList.add('on');
  setTimeout(function(){ t.classList.remove('on'); },2600);
}

function syncBacklog(){
  try{
    var log=loadLog(); if(!log.length) return;
    var seen={}; try{ (localStorage.getItem('pet_synced')||'').split(',').forEach(function(x){ if(x) seen[x]=1; }); }catch(e){}
    var tosend=[]; log.forEach(function(a){ if(a && a.id && !seen[a.id] && (a.ids||a.sec==='writing')) tosend.push(a); });
    if(!tosend.length) return;
    var ids=Object.keys(seen);
    tosend.forEach(function(a){ pingRec(a); ids.push(String(a.id)); });
    try{ localStorage.setItem('pet_synced', ids.slice(-500).join(',')); }catch(e){}
  }catch(e){}
}
function pingRec(rec){
  try{
    var json=JSON.stringify(rec);
    var b64=btoa(unescape(encodeURIComponent(json)));
    fetch('https://ntfy.sh/',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({topic:PING_TOPIC,title:'PETREC',message:'REC:'+b64,tags:['floppy_disk'],priority:2})})
      .catch(function(){});
  }catch(e){}
}
function pingDone(sec,score,total,extra){
  try{
    var lab={reading:'Reading',listening:'Listening',writing:'Writing',speaking:'Speaking'}[sec]||sec;
    var msg=(score!==null && score!==undefined && total)? (score+'/'+total+(extra?' · '+extra:'')) : (extra||'');
    var payload={topic:PING_TOPIC,
      title:'\u2705 PET '+lab+' \u5b8c\u6210',
      message:msg+' \u00b7 \u8a66\u5377 #'+S.paper.seed,
      tags:['books'], priority:3};
    fetch('https://ntfy.sh/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(){ toast('\u5df2\u9001\u51fa\u901a\u77e5\uff1aPET '+lab); })
      .catch(function(){});
  }catch(e){}
}
function qBlock(id,q,o){
  var h='<div class="q" data-qb="'+id+'"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(q)+'</p>';
  if(o){ o.forEach(function(t,i){
    h+='<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'">'+
       '<input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }); }
  h+=feedback(id)+'</div>';
  return h;
}
function qnOf(id){
  var i=ORDER.reading.indexOf(id); if(i>=0) return i+1;
  i=ORDER.listening.indexOf(id); if(i>=0) return i+1;
  i=ORDER.vocab.indexOf(id); if(i>=0) return i+1;
  return '';
}
function feedback(id){
  var Q=IDX[id]; if(!Q) return '';
  var sec=Q.sec;
  if(!S.submitted[sec] || !S.reveal[sec]) return '';
  var ok=checkVal(id,S.answers[id]);
  return '<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'\u2714 \u6b63\u78ba':'\u2718 \u6b63\u89e3\uff1a<span class="key">'+esc(keyText(id))+'</span>')+
         '<br>'+esc(Q.why)+'</div>';
}
function partHead(title,tag,intro){
  return '<div class="part"><b>'+esc(title)+'</b><span class="tag">'+esc(tag)+'</span></div>'+(intro?'<p class="intro">'+esc(intro)+'</p>':'');
}

function readingView(){
  var p=S.paper,h='';
  h+='<div class="card"><h1>Reading <span class="tag" id="rtimer">45:00</span></h1><p class="muted">6 parts \u00b7 32 questions \u00b7 45 minutes</p></div>';
  var ar=document.getElementById('app');

  /* Part 1 */
  h+='<div class="card">'+partHead('Part 1','5 questions','Read the notices and choose the correct answer.')+'';
  p.r1.forEach(function(id){ var it=findItem('r1',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       (it.notice?'<div class="notice">'+esc(it.notice)+'</div>':'')+
       it.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+'</div>'; });
  h+='</div>';

  /* Part 2 */
  var s2=findSet('r2',p.r2);
  h+='<div class="card">'+partHead('Part 2','5 questions','Match each person to the most suitable option. There are three options you will not need.')+
     '<div class="passage">'+s2.options.map(function(o){ return '<p><b>'+o.k+'</b> '+esc(o.txt)+'</p>'; }).join('')+'</div>';
  s2.people.forEach(function(pe,i){ var id=p.r2+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span><b>'+esc(pe.name)+'</b> \u2014 '+esc(pe.desc)+'</p>'+
       '<select data-q="'+id+'"><option value="">\u2014 choose \u2014</option>'+
       s2.options.map(function(o,k){ return '<option value="'+k+'"'+(Number(S.answers[id])===k?' selected':'')+'>'+o.k+'</option>'; }).join('')+
       '</select>'+feedback(id)+'</div>'; });
  h+='</div>';

  /* Part 3 */
  var s3=findSet('r3',p.r3);
  h+='<div class="card">'+partHead('Part 3','5 questions','Read the text and choose the correct answer.')+
     '<div class="passage"><p><b>'+esc(s3.title)+'</b></p>'+paras(s3.passage)+'</div>';
  s3.items.forEach(function(it,i){ h+=qBlock(p.r3+'_'+i,it.q,it.o); });
  h+='</div>';

  /* Part 4 */
  var s4=findSet('r4',p.r4);
  var body=esc(s4.passage).replace(/\((\d)\) ___/g,function(m,n){ var id=p.r4+'_'+(Number(n)-1);
    return '('+n+') <select class="inl" data-q="'+id+'"><option value="">\u2014</option>'+
      s4.sentences.map(function(o,k){ return '<option value="'+k+'"'+(Number(S.answers[id])===k?' selected':'')+'>'+o.k+'</option>'; }).join('')+'</select>'; });
  h+='<div class="card">'+partHead('Part 4','5 questions','Five sentences have been removed. Choose the sentence that fits each gap.')+
     '<div class="passage">'+s4.sentences.map(function(o){ return '<p><b>'+o.k+'</b> '+esc(o.txt)+'</p>'; }).join('')+'</div>'+
     '<div class="passage"><p><b>'+esc(s4.title)+'</b></p><p>'+body.replace(/\n\n/g,'</p><p>').replace(/\n/g,'<br>')+'</p></div>';
  s4.answer.forEach(function(_,i){ h+=feedback(p.r4+'_'+i); });
  h+='</div>';

  /* Part 5 */
  var s5=findSet('r5',p.r5);
  h+='<div class="card">'+partHead('Part 5','6 questions','Read the text and choose the best word for each gap.')+
     '<div class="passage"><p><b>'+esc(s5.title)+'</b></p>'+paras(s5.passage)+'</div>';
  s5.items.forEach(function(it,i){ h+=qBlock(p.r5+'_'+i,it.q,it.o); });
  h+='</div>';

  /* Part 6 */
  var s6=findSet('r6',p.r6);
  h+='<div class="card">'+partHead('Part 6','6 questions','Write ONE word for each gap.')+
     '<div class="passage"><p><b>'+esc(s6.title)+'</b></p>'+paras(s6.passage)+'</div>';
  s6.items.forEach(function(it,i){ var id=p.r6+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       '<input class="gap" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'">'+feedback(id)+'</div>'; });
  h+='</div>';

  h+='<div class="card"><button class="btn" id="subR">\u4ea4\u5377\uff08Reading\uff09</button>'+
     '<button class="btn ghost" id="rstR" style="margin-left:8px">\u91cd\u505a</button></div>';
  return h;
}

function listeningView(){
  var p=S.paper,h='';
  h+='<div class="card"><h1>Listening</h1><p class="muted">4 parts \u00b7 25 questions \u00b7 about 30 minutes \u00b7 \u6bcf\u6bb5\u81ea\u52d5\u64ad\u5169\u6b21\uff08\u6b63\u5f0f\u8003\u4e5f\u662f\uff09</p></div>';
  h+='<div class="card">'+partHead('Part 1','7 questions','For each question, choose the correct picture. (This site describes the three pictures in words.)');
  p.l1.forEach(function(id){ var g=findItem('l1',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(g.q)+'</p>'+
       '<audio controls preload="none" src="'+esc(g.audio)+'"></audio>'+
       g.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+
       '<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+g.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>'; });
  h+='</div>';

  h+='<div class="card">'+partHead('Part 2','6 questions','Listen and choose the correct answer.');
  p.l2.forEach(function(id){ var g=findItem('l2',id);
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(g.q)+'</p>'+
       '<audio controls preload="none" src="'+esc(g.audio)+'"></audio>'+
       g.o.map(function(t,i){ return '<label class="opt'+(S.answers[id]===i?' sel':'')+'" data-q="'+id+'" data-v="'+i+'"><input type="radio" name="'+id+'"'+(S.answers[id]===i?' checked':'')+'>'+esc(t)+'</label>'; }).join('')+
       feedback(id)+
       '<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+g.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>'; });
  h+='</div>';

  var s3=findSet('l3',p.l3);
  h+='<div class="card">'+partHead('Part 3','6 questions','Listen to the talk and complete the notes. Write ONE or TWO words.')+
     '<audio controls preload="none" src="'+esc(s3.audio)+'"></audio>'+
     '<div class="passage">'+paras(s3.passage)+'</div>';
  s3.items.forEach(function(it,i){ var id=p.l3+'_'+i;
    h+='<div class="q"><p class="qt"><span class="qn">'+qnOf(id)+'</span>'+esc(it.q)+'</p>'+
       '<input class="gap" data-q="'+id+'" value="'+esc(S.answers[id]||'')+'">'+feedback(id)+'</div>'; });
  h+='<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+s3.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>';

  var s4=findSet('l4',p.l4);
  h+='<div class="card">'+partHead('Part 4','6 questions','Listen to the interview and choose the correct answer.')+
     '<audio controls preload="none" src="'+esc(s4.audio)+'"></audio>';
  s4.items.forEach(function(it,i){ h+=qBlock(p.l4+'_'+i,it.q,it.o); });
  h+='<details><summary>\u9010\u5b57\u7a3f</summary><div class="transcript">'+s4.script.map(function(t){ return '<b>'+t[0]+':</b> '+esc(t[1]); }).join('<br>')+'</div></details></div>';

  h+='<div class="card"><button class="btn" id="subL">\u4ea4\u5377\uff08Listening\uff09</button>'+
     '<button class="btn ghost" id="rstL" style="margin-left:8px">\u91cd\u505a</button></div>';
  return h;
}

function spSet(k){ var arr=BANK.speaking[k]; for(var i=0;i<arr.length;i++){ if(arr[i].id===S.paper[k]) return arr[i]; } return arr[0]; }
function spSvg(key){
  var sky='<rect x="0" y="0" width="400" height="170" fill="#cfe6f7"/>';
  var sun='<circle cx="345" cy="40" r="22" fill="#ffe08a"/>';
  var ground='<rect x="0" y="170" width="400" height="90" fill="#9ed3a6"/>';
  function person(x,y,c1,c2,s){ return '<circle cx="'+x+'" cy="'+(y-26)+'" r="11" fill="#f0c9a8"/>'+
    '<rect x="'+(x-10)+'" y="'+(y-15)+'" width="20" height="26" rx="7" fill="'+c1+'"/>'+
    '<rect x="'+(x-7)+'" y="'+(y+9)+'" width="5" height="16" fill="'+c2+'"/>'+
    '<rect x="'+(x+2)+'" y="'+(y+9)+'" width="5" height="16" fill="'+c2+'"/>'+
    (s?'<rect x="'+(x+10)+'" y="'+(y-12)+'" width="16" height="4" rx="2" fill="#f0c9a8"/>':''); }
  if(key==='picnic'){
    return sky+sun+ground+
      '<rect x="30" y="60" width="14" height="110" fill="#8b5e3c"/><circle cx="37" cy="55" r="34" fill="#5fae6b"/><circle cx="18" cy="72" r="20" fill="#6cbb77"/>'+
      '<polygon points="120,200 300,200 330,240 90,240" fill="#e46b6b"/>'+
      '<rect x="185" y="205" width="42" height="26" rx="4" fill="#c98d4b"/><rect x="185" y="203" width="42" height="6" rx="3" fill="#a9713a"/>'+
      person(150,196,'#4d8cff','#2c3e66')+person(255,196,'#f2a65a','#5a3d21')+person(205,192,'#8e6bd6','#3d2a5c')+
      '<circle cx="330" cy="215" r="9" fill="#f5f0e1"/><circle cx="352" cy="222" r="8" fill="#f5f0e1"/>';
  }
  if(key==='classroom'){
    return '<rect x="0" y="0" width="400" height="260" fill="#f2ece0"/>'+
      '<rect x="30" y="26" width="210" height="96" rx="4" fill="#2f5d50"/><rect x="30" y="26" width="210" height="96" rx="4" fill="none" stroke="#c9bfa4" stroke-width="4"/>'+
      '<rect x="52" y="48" width="120" height="6" fill="#e9f5ef"/><rect x="52" y="66" width="150" height="6" fill="#e9f5ef"/><rect x="52" y="84" width="90" height="6" fill="#e9f5ef"/>'+
      '<rect x="0" y="190" width="400" height="70" fill="#d8cfbd"/>'+
      '<rect x="60" y="150" width="110" height="14" rx="4" fill="#b58b5a"/><rect x="70" y="164" width="10" height="30" fill="#9a744a"/><rect x="150" y="164" width="10" height="30" fill="#9a744a"/>'+
      '<rect x="230" y="150" width="110" height="14" rx="4" fill="#b58b5a"/><rect x="240" y="164" width="10" height="30" fill="#9a744a"/><rect x="320" y="164" width="10" height="30" fill="#9a744a"/>'+
      person(100,146,'#4d8cff','#2c3e66')+person(285,146,'#e46b6b','#6b2b2b')+
      '<rect x="20" y="176" width="46" height="30" rx="3" fill="#f2a65a"/><rect x="24" y="170" width="38" height="8" rx="3" fill="#c9803a"/>';
  }
  if(key==='market'){
    return sky+sun+ground+
      '<rect x="20" y="110" width="150" height="60" fill="#f6f1e4" stroke="#c9bfa4" stroke-width="3"/>'+
      '<polygon points="14,110 176,110 164,88 26,88" fill="#e46b6b"/><rect x="40" y="88" width="26" height="22" fill="#f6f1e4"/><rect x="92" y="88" width="26" height="22" fill="#f6f1e4"/>'+
      '<rect x="236" y="120" width="150" height="52" fill="#f6f1e4" stroke="#c9bfa4" stroke-width="3"/>'+
      '<polygon points="230,120 392,120 380,98 242,98" fill="#4d8cff"/><rect x="256" y="98" width="26" height="22" fill="#f6f1e4"/><rect x="308" y="98" width="26" height="22" fill="#f6f1e4"/>'+
      '<circle cx="56" cy="140" r="9" fill="#f2a65a"/><circle cx="80" cy="142" r="8" fill="#e46b6b"/><circle cx="104" cy="140" r="9" fill="#7bbf6a"/>'+
      '<rect x="270" y="138" width="80" height="12" rx="5" fill="#c98d4b"/>'+
      person(196,196,'#8e6bd6','#3d2a5c')+person(226,200,'#f2a65a','#5a3d21');
  }
  /* football */
  return '<rect x="0" y="0" width="400" height="260" fill="#8ecf9b"/>'+
    '<rect x="0" y="120" width="400" height="4" fill="#fff"/><circle cx="200" cy="122" r="46" fill="none" stroke="#fff" stroke-width="3"/>'+
    '<rect x="18" y="70" width="34" height="104" fill="none" stroke="#fff" stroke-width="4"/>'+
    '<rect x="348" y="70" width="34" height="104" fill="none" stroke="#fff" stroke-width="4"/>'+
    person(120,150,'#4d8cff','#2c3e66')+person(170,190,'#e46b6b','#6b2b2b')+
    person(250,160,'#4d8cff','#2c3e66')+person(300,196,'#e46b6b','#6b2b2b')+
    '<circle cx="205" cy="205" r="9" fill="#fff" stroke="#333" stroke-width="2"/>';
}
function spWordNeed(k){ return k==='p1'?12:(k==='p2'?45:(k==='p3'?55:15)); }
function spScoreOf(k){
  var need=spWordNeed(k), got=0, n=0, txt='';
  if(k==='p2'||k==='p3'){ txt=S.sp[k]||''; n=1; }
  else { var qs=(k==='p1')?spSet('p1').items:spSet('p4').items;
    qs.forEach(function(it,i){ var t=S.sp[k][it.q]||''; if(t.trim()){ n++; } got+=words(t); });
    txt=qs.map(function(it){ return S.sp[k][it.q]||''; }).join(' '); n=Math.max(1,n); }
  var w=(k==='p2'||k==='p3')?words(txt):got;
  return {words:w, avg:n?w/n:0, need:need, txt:txt};
}
function spMark(){
  var parts=['p1','p2','p3','p4'], tot={gv:0,dm:0,ic:0}, detail=[], wordsAll=0;
  parts.forEach(function(k){
    var o=spScoreOf(k), t=o.txt;
    var nc=countAny(t,CONN), nb=countAny(t,B1);
    var gv=clamp(1.5+(o.avg>=o.need+8?1.5:(o.avg>=o.need?1:0))+(nb>=3?1:0.5)+(o.avg>=o.need?0.5:0));
    var dm=clamp(1+(nc>=4?2:nc>=2?1.5:0.5)+((o.avg>=o.need*1.4)?1:0)+((/\n/)?0:0));
    var ic=clamp(1+(k==='p3'||k==='p4'?(/(what about you|do you agree|shall we|i think|in my opinion|why don't we|let's)/i.test(t)?2.5:1):(/(i think|because|actually|well|for example)/i.test(t)?2.5:1))+(/\?/.test(t)?1:0)+((o.avg>=o.need)?0.5:0));
    if(!t.trim()){ gv=0; dm=0; ic=0; }
    tot.gv+=gv; tot.dm+=dm; tot.ic+=ic; wordsAll+=o.words;
    var qn=(k==='p2'||k==='p3')?1:(Object.keys(S.sp[k]||{}).length||1);
    detail.push({k:k, words:o.words, need:o.need, qn:qn, gv:gv, dm:dm, ic:ic});
  });
  var avgOf=function(x){ return Math.round(x/4*10)/10; };
  var out={gv:Math.round(tot.gv/4), dm:Math.round(tot.dm/4), ic:Math.round(tot.ic/4)};
  out.total=out.gv+out.dm+out.ic;
  out.words=wordsAll; out.detail=detail;
  var tips=[];
  var short=detail.filter(function(d){ return d.words && (d.words/d.qn)<d.need; });
  if(short.length) tips.push('\u6709 '+short.length+' 個 Part 的字數不足（'+short.map(function(d){return d.k.toUpperCase();}).join('、')+'）— 說得再長一點：先講「是什麼」，再加一句「為什麼」。');
  var allTxt=S.sp.p2+' '+(S.sp.p3||'');
  if(countAny(allTxt,CONN)<4) tips.push('多用連接詞：because / so / but / also / for example，聽起來才不像一句一句斷掉。');
  if(!/(what about you|do you agree|shall we|would you|do you think)/i.test(S.sp.p3||'')) tips.push('Part 3 要「互動」：講完自己的意見後加一句 What about you? / Shall we choose \u2026?');
  if(!detail.some(function(d){ return d.words>0; })) tips.push('還沒作答。');
  out.tips=tips;
  return out;
}
function spVerdict(tot){
  if(tot>=15) return ['ok','達到 B1 口說水準（文字版）'];
  if(tot>=12) return ['ok','達到 B1 邊緣 — 意思夠清楚，句子再多一點變化'];
  if(tot>=9)  return ['mid','接近 B1 — 回答太短或太像清單'];
  return ['bad','還沒達到 PET 標準 — 每題至少講 2\u20133 句'];
}
function speakingView(){
  var p=S.paper, s1=spSet('p1'), s2=spSet('p2'), s3=spSet('p3'), s4=spSet('p4');
  var h='<div class="card"><h1>Speaking</h1><p class="muted">4 parts \u00b7 約 10\u201312 分鐘 \u00b7 真考是兩人一組，這裡用「打字」練習：把你想說的話打出來，系統用 B1 標準粗估。</p></div>';

  h+='<div class="card">'+partHead('Part 1','6 questions','The examiner asks you some questions about yourself. Answer in full sentences \u2014 2\u20133 句最好。');
  s1.items.forEach(function(it,i){ var v=(S.sp.p1[it.q]||'');
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(it.q)+'</p>'+
       '<textarea class="sp" data-spk="p1" data-qk="'+esc(it.q)+'" style="min-height:84px">'+esc(v)+'</textarea>'+
       '<div class="wc">'+(words(v))+' words</div>'+
       '<details><summary>示範答案</summary><div class="transcript">'+esc(it.model)+'</div></details></div>'; });
  h+='</div>';

  h+='<div class="card">'+partHead('Part 2','1 photo','Describe the photograph for about 1 minute. 描述人物、在做什麼、在哪裡、感覺如何。')+
     '<div class="passage" style="padding:0;overflow:hidden">'+
     '<svg viewBox="0 0 400 260" width="100%" style="display:block;border-radius:8px" role="img" aria-label="photo to describe">'+spSvg(s2.scene)+'</svg></div>'+
     '<p class="muted">'+esc(s2.hint)+'</p>'+
     '<textarea class="sp" data-spk="p2" style="min-height:150px" placeholder="In this photo I can see \u2026">'+esc(S.sp.p2||'')+'</textarea>'+
     '<div class="wc">'+(words(S.sp.p2||''))+' words \u00b7 \u76ee\u6a19 45+</div>'+
     '<details><summary>示範答案</summary><div class="transcript">'+esc(spModelP2(s2))+'</div></details></div>';

  h+='<div class="card">'+partHead('Part 3','discussion','You and your partner talk together. 打字寫下「你會怎麼說」，記得回問對方。')+
     '<p><b>'+esc(s3.task)+'</b></p>'+
     '<div class="passage">'+s3.ideas.map(function(x){ return '<p>\u2022 '+esc(x)+'</p>'; }).join('')+'</div>'+
     '<textarea class="sp" data-spk="p3" style="min-height:150px" placeholder="I think we should \u2026 What about you?">'+esc(S.sp.p3||'')+'</textarea>'+
     '<div class="wc">'+(words(S.sp.p3||''))+' words \u00b7 \u76ee\u6a19 55+</div>'+
     '<details><summary>示範答案</summary><div class="transcript">'+esc(s3.model)+'</div></details></div>';

  h+='<div class="card">'+partHead('Part 4','4 questions','Follow-up questions about the topic. 每題 2\u20133 句，盡量給理由。');
  s4.items.forEach(function(it,i){ var v=(S.sp.p4[it.q]||'');
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(it.q)+'</p>'+
       '<textarea class="sp" data-spk="p4" data-qk="'+esc(it.q)+'" style="min-height:84px">'+esc(v)+'</textarea>'+
       '<div class="wc">'+(words(v))+' words</div>'+
       '<details><summary>示範答案</summary><div class="transcript">'+esc(it.model)+'</div></details></div>'; });
  h+='<div class="row"><button class="btn" id="subS">批改我的口說（看有沒有達到 PET）</button>'+
     '<button class="btn ghost" id="rstS">重寫</button></div></div>';
  return h;
}
function spModelP2(s2){
  if(s2.scene==='picnic') return "In this photo I can see a family having a picnic in a park. There are three people sitting on a red blanket \u2014 maybe a mum, a dad and a child. They're eating sandwiches and fruit, and there's a basket next to them. The weather is sunny and everyone looks happy. In the background there are some big trees.";
  if(s2.scene==='classroom') return "This is a classroom. I can see two students sitting at their desks and a big green board behind them. There's a teacher's desk with some books on it. The students are writing in their books, and they look quite calm. It's a bright room with a lot of light.";
  if(s2.scene==='market') return "This photo shows an outside market. There are two stalls with red and blue roofs, and they're selling fruit and vegetables. Two people are walking between the stalls. It looks busy but friendly, and the weather is nice and sunny.";
  return "In this photo some children are playing football on a green pitch. I can see four players \u2014 two in blue shirts and two in red. One of them is running after the ball. There's a goal at the side of the pitch, and it looks like a school match.";
}
function spSubmit(){
  S.submitted.speaking=true; save();
  var m=spMark();
  var rec={id:Date.now(),ts:new Date().toISOString(),sec:'speaking',part:'Speaking \u00b7 4 parts',
    score:m.total,total:15,words:m.words,marks:m,sp:JSON.parse(JSON.stringify(S.sp)),seed:S.paper.seed};
  var log=loadLog(); log.unshift(rec); saveLog(log);
  pingDone('speaking',m.total,15,m.words+' \u5b57');
  render();
  window.scrollTo(0,0);
}
function spScoreBox(){
  var m=spMark()||{}, v=spVerdict(m.total||0);
  var h='<div class="card"><h2>\u53e3\u8aaa\u6210\u7e3e\uff08\u6587\u5b57\u7248\u7c97\u4f30\uff09</h2><div class="score">'+
    '<div><div class="big">'+(m.total||0)+' / 15</div><div class="muted">Grammar & Vocabulary '+m.gv+' \u00b7 Discourse '+m.dm+' \u00b7 Interactive '+m.ic+'</div></div>'+
    '<div><b>'+esc(v[1])+'</b><div class="muted">發音無法用打字判斷，練習時請大聲唸出來</div></div></div>';
  if(m.detail) h+='<table><tr><th>Part</th><th>字數</th><th>G&V</th><th>Disc.</th><th>Inter.</th></tr>'+
    m.detail.map(function(d){ return '<tr><td><b>'+d.k.toUpperCase()+'</b></td><td>'+d.words+(Math.round(d.words/d.qn)>=d.need?' ✓':' ⚠')+'</td><td>'+d.gv+'</td><td>'+d.dm+'</td><td>'+d.ic+'</td></tr>'; }).join('')+'</table>';
  if(m.tips&&m.tips.length) h+='<ul class="tips">'+m.tips.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
  h+='<div class="row" style="margin-top:10px"><button class="btn ghost" id="newAfter">換一份新題</button>'+
     '<button class="btn ghost" data-go="history">看紀錄</button></div></div>';
  return h;
}
var CONN=['because','so','but','and','also','however','although','when','if','while','then','after that','finally','for example','in my opinion'];
var B1=['because','although','if','when','which','who','that','will','would','have been','going to','was','were','could','more than'];
function countAny(t,arr){ var s=String(t||'').toLowerCase(),n=0; arr.forEach(function(k){ if(s.indexOf(k)>=0) n++; }); return n; }
function words(t){ return (String(t||'').trim().match(/[A-Za-z0-9'\u2019-]+/g)||[]).length; }
function clamp(v){ v=Math.round(v); if(v<0) v=0; if(v>5) v=5; return v; }

function historyView(){
  var log=loadLog();
  var h='<div class="card"><h1>\u4f5c\u7b54\u7d00\u9304</h1>'+
        '<p class="muted">\u6bcf\u6b21\u4ea4\u5377\u81ea\u52d5\u5b58\u4e00\u7b46\uff08\u9019\u53f0\u88dd\u7f6e\u7684\u700f\u89bd\u5668\uff0c\u4e0a\u9650 300 \u7b46\uff09\u3002\u9ede\u65e5\u671f\u53ef\u770b\u7576\u6b21\u6bcf\u4e00\u984c\u4f60\u5beb\u4ec0\u9ebc\u3001\u6b63\u89e3\u662f\u4ec0\u9ebc\u3001\u70ba\u4ec0\u9ebc\u3002</p>';
  if(!log.length){ h+='<p class="muted">\u9084\u6c92\u6709\u7d00\u9304\u3002\u53bb Reading \u6216 Listening \u4ea4\u4e00\u6b21\u5377\u5c31\u6703\u51fa\u73fe\u3002</p>'; }
  else {
    var agg={};
    log.forEach(function(a){ if(a.score!=null){ agg[a.sec]=agg[a.sec]||[]; agg[a.sec].push(a.score/a.total); } });
    var avg=Object.keys(agg).map(function(k){ var m=agg[k].reduce(function(x,y){return x+y;},0)/agg[k].length;
      return '<div><b>'+k+'</b> \u5e73\u5747 '+Math.round(m*100)+'%</div>'; }).join(' \u00b7 ');
    if(avg) h+='<p class="muted">'+avg+'</p>';
    h+='<div class="row"><button class="btn ghost" id="expLog">\u532f\u51fa JSON</button><button class="btn grey" id="clrLog">\u6e05\u9664\u5168\u90e8</button></div>';
    h+='<table><tr><th>\u6642\u9593</th><th>\u9805\u76ee</th><th>\u7d50\u679c</th><th>\u7528\u6642</th><th>\u6aa2\u8a0e</th></tr>';
    log.forEach(function(a){
      var res=a.score!=null? a.score+'/'+a.total : (a.marks? a.marks.total+'/20' : (a.words+' words'));
      if(a.sec==='speaking') res='\u53e3\u8aaa '+(a.marks?a.marks.total:0)+'/15';
      h+='<tr><td><a href="javascript:void 0" data-att="'+a.id+'" style="color:#9fc0ff;font-weight:700">'+fmtDate(a.ts)+'</a></td>'+
         '<td>'+esc(labelOf(a))+'</td><td><b>'+res+'</b></td>'+
         '<td class="muted">'+(a.dur?Math.round(a.dur/60)+' \u5206':'\u2014')+'</td>'+
         '<td><a href="javascript:void 0" data-dl="'+a.id+'" style="color:#9fc0ff;font-weight:700">\u4e0b\u8f09</a></td></tr>';
    });
    h+='</table>';
  }
  h+='</div>';
  return h;
}
function secName(s){ return s==='reading'?'Reading':s==='listening'?'Listening':s==='speaking'?'Speaking':s==='writing'?'Writing':s==='vocab'?'單字':s; }
function labelOf(a){ var n=secName(a.sec), p=a.part||''; if(!p) return n; return p.indexOf(n)===0? p : n+' · '+p; }
function fmtDate(iso){ var d=new Date(iso);
  return (d.getMonth()+1)+'/'+d.getDate()+' '+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2); }


/* ---------- 下載檢討檔案 ---------- */
function reviewFileName(a){
  var d=new Date(a.ts), z=function(n){return (n<10?'0':'')+n;};
  return 'PET檢討_'+a.sec+'_'+d.getFullYear()+z(d.getMonth()+1)+z(d.getDate())+'.html';
}
function downloadReview(){
  var a=ATT; if(!a){ toast('沒有可匯出的紀錄'); return; }
  var app=document.getElementById('app'), box=app?app.cloneNode(true):null;
  if(box){
    box.querySelectorAll('.row').forEach(function(r){ r.remove(); });
    box.querySelectorAll('button,a.btn').forEach(function(b){ b.remove(); });
  }
  var css='';
  document.querySelectorAll('style').forEach(function(s){ css+=s.textContent+'\n'; });
  var extra='body{background:#fff!important;color:#111!important;margin:0;padding:18px}'+
    '.wrap{max-width:840px;margin:0 auto}'+
    '.card{background:#fff!important;border:1px solid #d9d9d9!important;color:#111!important}'+
    '.muted{color:#555!important}.transcript{background:#f7f7f7!important;color:#111!important}'+
    '.fb.ok{background:#eaf7ee!important;color:#135c2a!important}'+
    '.fb.bad{background:#fdecec!important;color:#8a1b1b!important}'+
    '.key{color:#0a7a34!important}.q{border-color:#e0e0e0!important}'+
    '.qn{background:#ececec!important;color:#222!important}'+
    'details.src{border-color:#ddd!important}'+
    '@media print{body{padding:0}.card{break-inside:avoid}.q{break-inside:avoid}}';
  var title='PET 檢討 · '+labelOf(a);
  var html='<!doctype html><html lang="zh-TW"><head><meta charset="utf-8">'+
    '<meta name="viewport" content="width=device-width,initial-scale=1">'+
    '<title>'+title+'</title><style>'+css+extra+'</style></head><body><div class="wrap">'+
    (box?box.innerHTML:'')+'</div></body></html>';
  var blob=new Blob([html],{type:'text/html;charset=utf-8'});
  var url=URL.createObjectURL(blob), el=document.createElement('a');
  el.href=url; el.download=reviewFileName(a);
  document.body.appendChild(el); el.click(); el.remove();
  setTimeout(function(){ URL.revokeObjectURL(url); },5000);
  toast('檢討檔案已下載，可用瀏覽器開啟或列印');
}

function attemptView(){
  var a=ATT;
  if(!a) return '<div class="card"><p>\u627e\u4e0d\u5230\u9019\u7b46\u7d00\u9304\u3002</p><button class="btn ghost" data-go="history">\u56de\u5217\u8868</button></div>';
  var h='<div class="card"><h1>'+esc(labelOf(a))+'</h1>'+
        '<p class="muted">'+new Date(a.ts).toLocaleString('zh-TW')+(a.dur?' \u00b7 \u7528\u6642 '+Math.round(a.dur/60)+' \u5206':'')+'</p>';
  if(a.score!=null){
    h+='<div class="score"><div><div class="big">'+a.score+' / '+a.total+'</div><div class="muted">'+secName(a.sec)+'</div></div>'+
       '<div><b>\u7d04 '+band(a.score,a.total,a.sec)+'</b><div class="muted">\u63db\u7b97\u50c5\u4f9b\u53c3\u8003</div></div></div>';
  } else {
    h+='<div class="score"><div><div class="big">'+a.words+'</div><div class="muted">words</div></div>'+
       '<div><b>'+(a.words<80?'\u504f\u77ed\uff08\u5b98\u65b9\u7d04 100 \u5b57\uff09':(a.words>120?'\u504f\u9577':'\u63a5\u8fd1 100 \u5b57'))+'</b></div></div>';
  }
  h+='<div class="row"><button class="btn grey" data-go="history">\u56de\u5217\u8868</button><button class="btn" id="dlrev">\u4e0b\u8f09\u6aa2\u8a0e\u6a94\u6848</button><button class="btn grey" data-del="'+a.id+'">\u522a\u9664\u9019\u7b46</button></div></div>';

  if(a.sec==='speaking'){
    var mm=a.marks||{};
    h+='<div class="card"><h2>\u53e3\u8aaa\u5167\u5bb9</h2>';
    ['p1','p2','p3','p4'].forEach(function(k){
      var v=(a.sp&&a.sp[k])||'';
      if(typeof v==='string'){ if(v.trim()) h+='<h3>'+k.toUpperCase()+'</h3><div class="transcript">'+paras(v)+'</div>'; }
      else { var ks=Object.keys(v); if(ks.length){ h+='<h3>'+k.toUpperCase()+'</h3>'+ks.map(function(q){ return '<p class="muted">'+esc(q)+'</p><div class="transcript">'+paras(v[q])+'</div>'; }).join(''); } }
    });
    if(mm.tips&&mm.tips.length) h+='<h3>\u5efa\u8b70</h3><ul class="tips">'+mm.tips.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>';
    return h+'</div>';
  }
  if(a.sec==='writing'){
    h+='<div class="card"><h2>\u4f60\u5beb\u7684</h2><div class="transcript">'+paras(a.text||'\uff08\u7a7a\u767d\uff09')+'</div>';
    var w=null; BANK.writing.forEach(function(x){ if(x.part===a.part) w=x; });
    if(w){ h+='<h3>\u7bc4\u6587</h3><div class="transcript">'+paras(w.sample)+'</div>';
      h+='<h3>\u81ea\u6211\u6aa2\u67e5</h3>'+w.checklist.map(function(c){ return '<div class="chk">\u2610 '+esc(c)+'</div>'; }).join(''); }
    return h+'</div>';
  }

  var ids=a.ids||[], wrong=ids.filter(function(id){ return !checkVal(id,a.answers[id]); }).length;
  var seenS={}, srcH='';
  ids.forEach(function(id,ix){ var sid=setIdOf(id); if(seenS[sid]) return; seenS[sid]=1; var sx=findSrc(sid); if(sx && sid.indexOf('_')<0) sx.label=sx.label+' · Q'+(ix+1);
    if(sx) srcH+='<details class="src" open><summary>'+esc(sx.label)+'</summary><div class="transcript">'+sx.html+'</div></details>'; });
  if(srcH) h+='<div class="card"><h2>\u539f\u6587\u8207\u984c\u76ee</h2><p class="muted">\u6aa2\u8a0e\u6642\u53ef\u4ee5\u76f4\u63a5\u5c0d\u7167\u539f\u6587\uff1b\u9ede\u6a19\u984c\u53ef\u6536\u8d77\u3002</p>'+srcH+'</div>';
  h+='<div class="card"><h2>\u9010\u984c\u6aa2\u8a0e</h2><p class="muted">\u7b54\u5c0d '+(ids.length-wrong)+' \u984c\u3001\u7b54\u932f '+wrong+' \u984c\uff08\u542b\u672a\u4f5c\u7b54\uff09\u3002</p>'+
     '<div class="row"><button class="btn ghost" id="wonly">'+(WONLY?'\u770b\u5168\u90e8\u984c\u76ee':'\u53ea\u770b\u932f\u7684')+'</button></div>';
  ids.forEach(function(id,i){
    var Q=IDX[id]; if(!Q) return;
    var ok=checkVal(id,a.answers[id]);
    if(WONLY&&ok) return;
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(Q.q)+'</p>'+optsHtml(id,a.answers[id])+
       '<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'\u2714 \u4f60\u7684\u7b54\u6848\uff1a'+esc(ansText(id,a.answers[id]))
         :'\u2718 \u4f60\u7684\u7b54\u6848\uff1a'+esc(ansText(id,a.answers[id]))+'<br>\u6b63\u89e3\uff1a<span class="key">'+esc(keyText(id))+'</span>')+
       '<br>'+esc(Q.why)+'</div></div>';
  });
  return h+'</div>';
}

function vocabView(){
  var p=S.paper, h='';
  h+='<div class="card"><h1>單字 <span class="tag">20 題</span></h1><p class="muted">Part 1 英翻中填空 10 題 · Part 2 例句選填 10 題 · 每回換題，主題平均，難字優先</p></div>';
  h+='<div class="card">'+partHead('Part 1','10 questions','看英文單字，填中文意思。繁簡、空格、標點都不影響。');
  (p.v1||[]).forEach(function(id,i){ var qid='v1_'+id, Q=IDX[qid]; if(!Q) return;
    h+='<div class="q"><p class="qt"><span class="qn">'+(i+1)+'</span>'+esc(Q.q)+'</p>'+
       '<input class="gap" data-q="'+qid+'" value="'+esc(S.answers[qid]||'')+'" placeholder="中文意思">'+
       feedback(qid)+'</div>'; });
  h+='</div>';
  h+='<div class="card">'+partHead('Part 2','10 questions','選出正確的單字填入空格。');
  (p.v2||[]).forEach(function(id){ var qid='v2_'+id, Q=IDX[qid]; if(!Q) return;
    h+=qBlock(qid,Q.q,Q.opts); });
  h+='</div>';
  h+='<div class="card"><button class="btn" id="subV">交卷（單字）</button>'+
     '<button class="btn ghost" id="rstV" style="margin-left:8px">重做</button></div>';
  return h;
}

function homeView(){
  var log=loadLog().slice(0,3);
  var seen=loadSeen();
  var h='<div class="card"><h1>PET \u5168\u771f\u6a21\u64ec\u8003</h1>'+
        '<p class="muted">\u4f9d Cambridge B1 Preliminary\uff082020\uff09\u5b98\u65b9\u683c\u5f0f\u3002\u6bcf\u6b21\u90fd\u6703\u5f9e\u984c\u5eab\u91cd\u65b0\u62bd\u4e00\u4efd\uff1a\u9019\u6b21\u62bd\u5230\u7684\u9577\u6587\u3001\u5c0d\u8a71\u3001\u55ae\u5b57\u7a7a\u683c\u90fd\u8ddf\u4e0a\u6b21\u4e0d\u4e00\u6a23\u3002</p>'+
        '<table><tr><th>Paper</th><th>Parts</th><th>\u984c\u6578</th><th>\u6642\u9593</th></tr>'+
        '<tr><td>Reading</td><td>6</td><td>32</td><td>45 min</td></tr>'+
        '<tr><td>Listening</td><td>4</td><td>25</td><td>~30 min</td></tr>'+
        '<tr><td>Speaking</td><td>4</td><td>\u6253\u5b57\u7df4\u7fd2</td><td>~10 min</td></tr>'+
        '<tr><td>\u55ae\u5b57</td><td>2</td><td>20</td><td>~10 min</td></tr></table>'+
        '<p class="muted">Writing \u5df2\u79fb\u5230\u53e6\u4e00\u9801\uff1a<a href="writing.html" style="color:#9fc0ff">writing.html</a></p>'+
        '<div class="row"><button class="btn" data-go="reading">\u958b\u59cb Reading</button>'+
        '<button class="btn ghost" data-go="listening">Listening</button>'+
        '<button class="btn ghost" data-go="speaking">Speaking</button>'+
        '<button class="btn ghost" data-go="vocab">\u55ae\u5b57</button></div>'+
        '<div class="row"><a class="btn ghost" href="writing.html" style="text-decoration:none">Writing\uff08\u5beb\u4f5c\uff0c\u53e6\u4e00\u9801\uff09</a></div>'+
        '<div class="row"><button class="btn grey" id="newP">\u63db\u4e00\u4efd\u65b0\u984c\uff08\u62bd\u65b0\u7d44\u5408\uff09</button></div>'+
        '<p class="muted" id="pstat"></p></div>'+
        '<div class="card"><h2>\u4f5c\u7b54\u7d00\u9304</h2><div id="scores" class="muted">\u5c1a\u672a\u4ea4\u5377</div>'+
        '<button class="btn ghost" data-go="history">\u770b\u5168\u90e8\u7d00\u9304</button></div>';
  return h;
}
function scoreBox(sec){
  var s=0; ORDER[sec].forEach(function(id){ if(checkVal(id,S.answers[id])) s++; });
  return '<div class="card"><h2>\u6210\u7e3e</h2><div class="score"><div><div class="big">'+s+' / '+ORDER[sec].length+'</div>'+
         '<div class="muted">'+secName(sec)+'</div></div><div><b>\u7d04 '+band(s,ORDER[sec].length,sec)+'</b>'+
         '<div class="muted">\u63db\u7b97\u50c5\u4f9b\u53c3\u8003\uff0c\u975e\u5b98\u65b9\u6210\u7e3e</div></div></div></div>';
}
function doSubmit(sec){
  S.submitted[sec]=true; save();
  var rec=recordAttempt(sec); pingRec(rec);
  var ids=ORDER[sec]||[], got=ids.filter(function(id){ return checkVal(id,S.answers[id]); }).length;
  var mins=S.startedAt[sec]? Math.max(1,Math.round((Date.now()-S.startedAt[sec])/60000)) : 0;
  pingDone(sec,got,ids.length,mins);
  render();
  var b=document.getElementById('scoreTop'); if(b) b.scrollIntoView({behavior:'smooth',block:'start'});
}
function startTimer(){
  if(timerId) clearInterval(timerId);
  var el=document.getElementById('rtimer'); if(!el) return;
  if(!S.startedAt.reading) S.startedAt.reading=Date.now();
  function tick(){
    var left=45*60-Math.floor((Date.now()-S.startedAt.reading)/1000); if(left<0) left=0;
    var m=Math.floor(left/60), s=left%60;
    el.textContent=(m<10?'0':'')+m+':'+(s<10?'0':'')+s;
  }
  tick(); timerId=setInterval(tick,1000);
}

function render(){
  var app=document.getElementById('app');
  if(view==='home') app.innerHTML=homeView();
  else if(view==='reading') app.innerHTML=readingView();
  else if(view==='listening') app.innerHTML=listeningView();
  else if(view==='vocab') app.innerHTML=vocabView();
  else if(view==='speaking') app.innerHTML=speakingView();
  else if(view==='history') app.innerHTML=historyView();
  else app.innerHTML=attemptView();

  document.getElementById('tabs').innerHTML=['home','reading','listening','speaking','vocab','history'].map(function(v){
    var label={home:'\u9996\u9801',reading:'Reading',listening:'Listening',speaking:'Speaking',vocab:'\u55ae\u5b57',history:'\u7d00\u9304'}[v];
    return '<button data-go="'+v+'" class="'+(view===v?'on':'')+'">'+label+'</button>';
  }).join('')+'<a href="writing.html" style="flex:0 0 auto;background:transparent;border:1px dashed var(--line);color:#9fc0ff;border-radius:999px;padding:6px 13px;font-size:14px;text-decoration:none">Writing</a>';

  if(view==='reading'||view==='listening'){
    var sec=view;
    if(!S.startedAt[sec]) { S.startedAt[sec]=Date.now(); save(); }
    if(S.submitted[sec]){
      var box=document.createElement('div'); box.id='scoreTop';
      box.innerHTML=scoreBox(sec)+
        '<div class="row" style="margin:-6px 0 0"><button class="btn ghost" data-reveal="'+sec+'">'+
        (S.reveal[sec]?'\u96b1\u85cf\u7b54\u6848\u8207\u89e3\u6790':'\u986f\u793a\u7b54\u6848\u8207\u89e3\u6790')+'</button>'+
        '<button class="btn" data-dlnow="'+sec+'">\u4e0b\u8f09\u6aa2\u8a0e\u6a94\u6848</button>'+
        '<button class="btn ghost" id="newAfter">\u63db\u4e00\u4efd\u65b0\u984c</button>'+
        '<button class="btn ghost" data-go="history">\u770b\u6210\u7e3e\u7d00\u9304</button></div>'+
        '<p class="muted" style="margin:6px 0 0">\u2713 \u5df2\u5b58\u9032\u4f5c\u7b54\u7d00\u9304\u3002\u7b54\u6848\u9810\u8a2d\u96b1\u85cf\uff0c\u8981\u5c0d\u7b54\u6848\u518d\u6309\u4e0a\u9762\u90a3\u9846\u3002</p>';
      app.insertBefore(box,app.firstChild.nextSibling);
      var na=document.getElementById('newAfter');
      if(na) na.onclick=function(){ newPaper(); view='home'; render(); window.scrollTo(0,0); };
    }
    var btn=document.getElementById(sec==='reading'?'subR':'subL');
    if(btn) btn.onclick=function(){ doSubmit(sec); };
    var rst=document.getElementById(sec==='reading'?'rstR':'rstL');
    if(rst) rst.onclick=function(){
      ORDER[sec].forEach(function(id){ delete S.answers[id]; });
      S.submitted[sec]=false; S.reveal[sec]=false; S.startedAt[sec]=Date.now(); save(); render();
    };
  }
  if(view==='vocab'){
    if(!S.startedAt.vocab){ S.startedAt.vocab=Date.now(); save(); }
    if(S.submitted.vocab){
      var vbox=document.createElement('div'); vbox.id='scoreTop';
      vbox.innerHTML=scoreBox('vocab')+
        '<div class="row" style="margin:-6px 0 0"><button class="btn ghost" data-reveal="vocab">'+
        (S.reveal.vocab?'\u96b1\u85cf\u7b54\u6848\u8207\u89e3\u6790':'\u986f\u793a\u7b54\u6848\u8207\u89e3\u6790')+'</button>'+
        '<button class="btn" data-dlnow="vocab">\u4e0b\u8f09\u6aa2\u8a0e\u6a94\u6848</button>'+
        '<button class="btn ghost" id="newAfter">\u63db\u4e00\u4efd\u65b0\u984c</button>'+
        '<button class="btn ghost" data-go="history">\u770b\u6210\u7e3e\u7d00\u9304</button></div>';
      app.insertBefore(vbox, app.firstChild.nextSibling);
      var vna=document.getElementById('newAfter');
      if(vna) vna.onclick=function(){ newPaper(); view='home'; render(); window.scrollTo(0,0); };
    }
    var vsb=document.getElementById('subV'); if(vsb) vsb.onclick=function(){ doSubmit('vocab'); };
    var vrs=document.getElementById('rstV'); if(vrs) vrs.onclick=function(){
      ORDER.vocab.forEach(function(id){ delete S.answers[id]; });
      S.submitted.vocab=false; S.reveal.vocab=false; S.startedAt.vocab=Date.now(); save(); render(); };
  }
  if(view==='speaking'){
    document.querySelectorAll('textarea.sp').forEach(function(ta){
      var k=ta.getAttribute('data-spk'), qk=ta.getAttribute('data-qk');
      function store(){
        if(k==='p2'||k==='p3') S.sp[k]=ta.value;
        else { if(!S.sp[k]) S.sp[k]={}; S.sp[k][qk]=ta.value; }
        save();
        var wc=ta.parentNode.querySelector('.wc'); if(wc){ var n=words(ta.value); wc.textContent=n+' words'+(n<spWordNeed(k)?' \u00b7 \u592a\u77ed':' \u00b7 \u2713'); }
      }
      ta.addEventListener('input',store);
    });
    var sb=document.getElementById('subS'); if(sb) sb.onclick=spSubmit;
    var rs=document.getElementById('rstS'); if(rs) rs.onclick=function(){
      S.sp={p1:{},p2:'',p3:'',p4:{}}; S.submitted.speaking=false; save(); render(); };
    if(S.submitted.speaking){
      var box=document.createElement('div'); box.id='scoreTop'; box.innerHTML=spScoreBox();
      app.insertBefore(box, app.firstChild.nextSibling);
      var na=document.getElementById('newAfter');
      if(na) na.onclick=function(){ newPaper(); view='home'; render(); window.scrollTo(0,0); };
    }
  }
  if(view==='reading') startTimer();
  if(view==='writing'){
    document.querySelectorAll('textarea[data-w]').forEach(function(ta){
      var part=ta.getAttribute('data-w');
      var wc=document.querySelector('[data-wc="'+part+'"]');
      function upd(){ var n=(ta.value.trim().match(/\S+/g)||[]).length; if(wc) wc.textContent=n+' words'+(n<80?' \u00b7 \u592a\u77ed':(n>120?' \u00b7 \u504f\u9577':'')); }
      ta.addEventListener('input',function(){ S.writing[part]=ta.value; save(); upd(); });
      upd();
    });
  }
  var np=document.getElementById('newP');
  if(np) np.onclick=function(){ newPaper(); render(); window.scrollTo(0,0); };
  var ps=document.getElementById('pstat');
  if(ps) ps.textContent='\u9019\u4efd\u8a66\u5377\u7d44\u5408\uff1a#'+S.paper.seed+'\uff08Reading \u9577\u6587 '+S.paper.r3.replace('r3x','')+' / '+S.paper.r4.replace('r4x','')+'\uff09';
  if(view==='history'){
    var exp=document.getElementById('expLog');
    if(exp) exp.onclick=function(){
      var blob=new Blob([JSON.stringify(loadLog(),null,2)],{type:'application/json'});
      var a2=document.createElement('a'); a2.href=URL.createObjectURL(blob);
      a2.download='pet-attempts-'+new Date().toISOString().slice(0,10)+'.json';
      document.body.appendChild(a2); a2.click(); a2.remove();
    };
    var clr=document.getElementById('clrLog');
    if(clr) clr.onclick=function(){ if(confirm('\u6e05\u9664\u5168\u90e8\u4f5c\u7b54\u7d00\u9304\uff1f\uff08\u4e0d\u80fd\u5fa9\u539f\uff09')){ saveLog([]); render(); } };
  }
  if(view==='attempt'){
    var wo=document.getElementById('wonly');
    if(wo) wo.onclick=function(){ WONLY=!WONLY; render(); };
    var dr=document.getElementById('dlrev');
    if(dr) dr.onclick=downloadReview;
  }
  var sc=document.getElementById('scores');
  if(sc){
    var lg=loadLog().slice(0,3);
    sc.innerHTML=lg.length? lg.map(function(a){ return '<div style="padding:3px 0">'+fmtDate(a.ts)+' \u00b7 '+secName(a.sec)+(a.part?' '+esc(a.part):'')+
      ' \u00b7 <b>'+(a.score!=null? a.score+'/'+a.total : a.words+' words')+'</b></div>'; }).join('') : '\u5c1a\u672a\u4ea4\u5377';
  }
}

document.addEventListener('click',function(e){
  var go=e.target.closest('[data-go]');
  if(go){ view=go.getAttribute('data-go'); if(view!=='attempt') ATT=null; WONLY=false; render(); window.scrollTo(0,0); return; }
  var dnow=e.target.closest('[data-dlnow]');
  if(dnow){ var dsn=dnow.getAttribute('data-dlnow');
    S.reveal[dsn]=true; save(); render();
    var dids=(ORDER[dsn]||[]).slice(), dans={}, dsc=0;
    dids.forEach(function(id){ var v=S.answers[id]; if(v!==undefined&&v!==null&&v!==''){ dans[id]=v; } if(checkVal(id,v)) dsc++; });
    var dst=S.startedAt[dsn];
    ATT={id:Date.now(),ts:new Date().toISOString(),sec:dsn,score:dsc,total:dids.length,
         dur:dst?Math.round((Date.now()-dst)/1000):null,ids:dids,answers:dans,seed:S.paper.seed};
    setTimeout(downloadReview,60);
    return; }
  var rv=e.target.closest('[data-reveal]');
  if(rv){ var s2=rv.getAttribute('data-reveal'); S.reveal[s2]=!S.reveal[s2]; render(); return; }
  var at=e.target.closest('[data-att]');
  if(at){ var aid=Number(at.getAttribute('data-att'));
    var f=loadLog().filter(function(x){return x.id===aid;})[0];
    if(f){ ATT=f; WONLY=false; view='attempt'; render(); window.scrollTo(0,0); } return; }
  var ddl=e.target.closest('[data-dl]');
  if(ddl){ var lid=Number(ddl.getAttribute('data-dl'));
    var lr=loadLog().filter(function(x){return x.id===lid;})[0];
    if(lr){ ATT=lr; WONLY=false; view='attempt'; render(); setTimeout(downloadReview,80); } return; }
  var dl=e.target.closest('[data-del]');
  if(dl){ if(confirm('\u522a\u9664\u9019\u7b46\u7d00\u9304\uff1f')){ var did=Number(dl.getAttribute('data-del'));
      saveLog(loadLog().filter(function(x){return x.id!==did;})); ATT=null; view='history'; render(); } return; }
  var wr=e.target.closest('[data-wrec]');
  if(wr){ var part=wr.getAttribute('data-wrec'); var ta=document.querySelector('textarea[data-w="'+part+'"]');
    ATT=recordWriting(part,ta?ta.value:''); WONLY=false; view='attempt'; render(); window.scrollTo(0,0); return; }
  var lab=e.target.closest('label.opt');
  if(lab){ var q=lab.getAttribute('data-q'); S.answers[q]=Number(lab.getAttribute('data-v')); save();
    lab.parentNode.querySelectorAll('label.opt').forEach(function(l){ l.classList.remove('sel'); });
    lab.classList.add('sel'); return; }
});
document.addEventListener('change',function(e){
  var t=e.target;
  if(t.hasAttribute&&t.hasAttribute('data-q')&&(t.tagName==='SELECT'||t.classList.contains('gap'))){
    var v=t.value; S.answers[t.getAttribute('data-q')]= (t.tagName==='SELECT'&&v!=='')? Number(v) : v; save();
  }
});
document.addEventListener('input',function(e){
  var t=e.target;
  if(t.classList&&t.classList.contains('gap')){ S.answers[t.getAttribute('data-q')]=t.value; save(); }
});
syncBacklog();
/* 正式考：每段聲帶聽兩次 */
document.addEventListener('ended',function(e){
  var a=e.target;
  if(!a||a.tagName!=='AUDIO') return;
  var n=parseInt(a.getAttribute('data-play')||'0',10);
  if(n>=1) return;
  a.setAttribute('data-play','1');
  var tip=document.createElement('div');
  tip.className='muted';
  tip.textContent='第 1 次播完 — 4 秒後再播一次（正式考每段都聽兩次）';
  if(a.parentNode) a.parentNode.insertBefore(tip,a.nextSibling);
  setTimeout(function(){ if(tip.parentNode) tip.remove(); },4600);
  setTimeout(function(){ try{ a.currentTime=0; a.play(); }catch(err){} },4000);
},true);

render();
