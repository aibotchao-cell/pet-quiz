import io, json, re
p = 'index.html'
s = io.open(p, encoding='utf-8').read()

passage = (
    "##The town that said no to cars\n\n"
    "When the council of Marlowe, a small town in the north of England, closed the main street to cars three years ago, "
    "not everyone was pleased. Shopkeepers warned that customers would drive to the out-of-town shopping centre instead, "
    "and for the first six months takings did fall by about a fifth.\n\n"
    "Three years later the picture looks different. The street is now full of tables and chairs, and the number of empty "
    "shops has fallen from eleven to three. \"We were the loudest complainers,\" admits Ruth Bailey, who has run a bookshop "
    "on the street for twenty years. \"I was sure it would ruin us. In fact my best customers now arrive by bike and stay "
    "twice as long.\"\n\n"
    "Not everything has worked. Deliveries are only allowed before ten in the morning, and some drivers simply ignore the "
    "rules. The council employs two people to check the street, which costs more than the parking meters ever earned. Bus "
    "passengers also complain that the free bus, introduced to replace the parking spaces, stops running at six in the "
    "evening, so people who work late still drive.\n\n"
    "Perhaps the most surprising result is who uses the street. A survey last spring found that a third of the visitors "
    "came from other towns, and that most of them had heard about Marlowe from friends rather than from advertising. "
    "Councillors in two neighbouring towns are now under pressure to copy the idea, although support there is far from "
    "certain. \"People forget how angry everyone was at the start,\" says Bailey. \"You have to be patient for about two "
    "years before you can judge something like this.\"\n\n"
    "Researchers who study city centres say the lesson is not that cars are always the problem. Towns that succeed, they "
    "argue, are the ones that give people a reason to stay — cafes, trees, places to sit — rather than simply removing "
    "the traffic and hoping for the best."
)

start = s.index('passage:"##The town')
end = s.index('",', start)
old = s[start:end + 2]
new = 'passage:' + json.dumps(passage, ensure_ascii=False) + ','
s = s[:start] + new + s[end + 2:]
io.open(p, 'w', encoding='utf-8').write(s)
print('replaced', len(old), '->', len(new))
print('check:', json.dumps(passage, ensure_ascii=False)[:80])
