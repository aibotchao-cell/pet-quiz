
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
