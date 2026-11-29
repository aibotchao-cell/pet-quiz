"""生成 PET 聽力測驗音檔（Google TTS，逐句合成 → 男聲降調 → 拼接）。

edge-tts 目前回 403（微軟 DRM token 擋），改用 gTTS。
男聲處理：asetrate 降 12% 再 atempo 補回長度，音高明顯較低但仍自然。

用法：python tools/gen_audio.py
輸出：audio/l1.mp3 ~ l5.mp3
"""
import os
import subprocess
import tempfile

from gtts import gTTS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "audio")
TMP = tempfile.mkdtemp(prefix="petaud_")

SR = 24000
SILENCE = 0.4
MALE_PITCH = 0.88          # 12% 降調
SPEAK_TLD = "co.uk"        # 英式發音

SCRIPTS = {
    "l1": [
        ("W", "Hi Marco, it's Lucy. Are we still going to the match on Saturday?"),
        ("M", "Hi Lucy. Yes, but it's not at three any more. They've moved it to half past five."),
        ("W", "Oh no, that's late. I'm meeting my sister at seven."),
        ("M", "You'll still have time. It's only twenty minutes from the ground to the cafe."),
        ("W", "True. And how much are the tickets?"),
        ("M", "Twelve pounds, but students pay eight. Bring your student card."),
        ("W", "I will. Where shall we meet?"),
        ("M", "Outside the north gate. The west gate is closed for building work."),
        ("W", "Right. Shall I bring anything?"),
        ("M", "Just a rain jacket. The forecast is awful for Saturday."),
        ("W", "OK. See you outside the north gate at five."),
    ],
    "l2": [
        ("M", "Good morning. I bought these trainers here last Friday, and the zip has already broken."),
        ("W", "I'm sorry about that. Do you have the receipt?"),
        ("M", "Yes, here it is. I paid by card."),
        ("W", "Thank you. We could repair them, or give you a refund. But we don't have this size in stock, so I can't exchange them today."),
        ("M", "My daughter needs them for a school trip on Thursday."),
        ("W", "That's a problem. A refund goes back to your card, and that usually takes three working days."),
        ("M", "Thursday is too soon for that."),
        ("W", "Then may I suggest the blue pair? They're the same price, and she can use them this week."),
        ("M", "Are they the same size?"),
        ("W", "They are. And if she doesn't like the colour, bring them back next week and we'll sort something out."),
        ("M", "All right, we'll take the blue ones. Thanks for your help."),
    ],
    "l3": [
        ("M", "Excuse me, I'd like to join the library, please."),
        ("W", "Of course. Are you a student here?"),
        ("M", "Yes, first year. Someone told me it's free for students."),
        ("W", "It is, but you still need two photos and your student card. The form takes about five minutes."),
        ("M", "I don't have any photos with me."),
        ("W", "There's a machine just by the entrance. It's three pounds for four photos."),
        ("M", "Fine, I'll get some. Can I take books out today?"),
        ("W", "Not until your card is ready. That takes about ten minutes after you hand in the form."),
        ("M", "And how many books can I borrow?"),
        ("W", "Six at a time, for three weeks. You can renew them online twice."),
        ("M", "Good. Oh, one more thing. What time do you close?"),
        ("W", "Six today, not eight, because there's a concert in the hall. So you'll need to hurry."),
    ],
    "l4": [
        ("W", "Good morning, Greenfield Summer Camp. How can I help you?"),
        ("M", "Hello. I'm calling about the sailing course for my son. He's thirteen."),
        ("W", "We have two courses for that age. The beginners' course runs from the fourteenth to the eighteenth of July, and the improvers' course is the week after."),
        ("M", "He's done a little sailing already. Which would you recommend?"),
        ("W", "If he can already steer a boat, the improvers' course is the better one for him. But he'll have to pass a short test on the first morning."),
        ("M", "That's fine, he'd enjoy that. How much does it cost?"),
        ("W", "Two hundred and forty pounds for the week, and that includes lunch. Wetsuits are fifteen pounds extra, or he can bring his own."),
        ("M", "We've got a wetsuit at home, so we'll bring it."),
        ("W", "Good. He'll also need a towel, sun cream and a pair of old trainers. Not new ones, they get completely ruined."),
        ("M", "Understood. Is there a form to fill in?"),
        ("W", "Yes, and it must be signed by a parent. We need it by the thirtieth of June."),
        ("M", "Can I send it by email?"),
        ("W", "A photo of the signed form is fine. Send it to the office address on our website."),
        ("M", "And what time does the course start?"),
        ("W", "Nine o'clock, but on the first day please arrive at half past eight so we can register everybody."),
        ("M", "Half past eight. Thank you very much."),
    ],
    "l5": [
        ("W", "Good afternoon, and welcome to the Riverside Museum. The main gallery closes at five, but the special exhibition about dinosaurs stays open until seven on Wednesdays. "
              "Photography is allowed, but please do not use a flash near the paintings. "
              "Bags larger than a school bag must be left in the free lockers by the entrance, because the cloakroom is closed for repairs this week. "
              "The cafe on the second floor is open until half past four. After that, drinks are available from the machine next to the shop. "
              "Finally, the talk on ancient Egypt has been moved from room three to the lecture theatre, and it now begins at two fifteen instead of two o'clock."),
        ("M", "Attention, passengers. The four forty train to Oxford is delayed by about twenty minutes because of a signal failure near Reading. "
              "Passengers travelling to the airport should change at Oxford and take the bus from stand C, not stand A, as the notice on platform two says. "
              "We are sorry for the delay."),
    ],
}


def ff(args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args, check=True)


def synth(spk, text, path):
    raw = path + ".raw.mp3"
    gTTS(text=text, lang="en", tld=SPEAK_TLD, slow=False).save(raw)
    if spk == "M":
        af = f"asetrate={SR}*{MALE_PITCH},aresample={SR},atempo={1/MALE_PITCH:.4f}"
    else:
        af = f"aresample={SR}"
    ff(["-i", raw, "-filter:a", af, "-ar", str(SR), "-ac", "1", "-b:a", "64k", path])


def main():
    os.makedirs(OUT, exist_ok=True)
    silence = os.path.join(TMP, "sil.mp3")
    ff(["-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(SILENCE),
        "-ar", str(SR), "-ac", "1", "-b:a", "64k", silence])

    for name, turns in SCRIPTS.items():
        parts = []
        for i, (spk, text) in enumerate(turns):
            p = os.path.join(TMP, f"{name}_{i}.mp3")
            synth(spk, text, p)
            parts.append(p)
            if i < len(turns) - 1:
                parts.append(silence)
        lst = os.path.join(TMP, f"{name}.txt")
        with open(lst, "w", encoding="utf-8") as f:
            for p in parts:
                f.write("file '%s'\n" % p.replace("\\", "/"))
        dest = os.path.join(OUT, f"{name}.mp3")
        ff(["-f", "concat", "-safe", "0", "-i", lst,
            "-c:a", "libmp3lame", "-b:a", "64k", "-ar", str(SR), "-ac", "1", dest])
        dur = subprocess.run(
            ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", dest],
            capture_output=True, text=True,
        ).stdout.strip()
        print(f"{name}.mp3  {os.path.getsize(dest)//1024} KB  {float(dur):.1f}s")


if __name__ == "__main__":
    main()
