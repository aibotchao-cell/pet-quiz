import io
p = 'index.html'
s = io.open(p, encoding='utf-8').read()
lines = s.split('\n')
for i, l in enumerate(lines):
    if '##The town that said no to cars' in l:
        n = l.replace('\\\\n', '\\n').replace('\\\\"', '\\"')
        print('line', i + 1, 'double-backslashes before:', l.count('\\\\'), 'after:', n.count('\\\\'))
        lines[i] = n
io.open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print('done')
