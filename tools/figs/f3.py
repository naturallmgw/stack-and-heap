from svg import Fig
f = Fig(860, 340)
f.text(20, 26, 'Bitwise operators work on each bit', size=14, weight=700, mono=False)
a = '11001010'; b = '10011001'
def row(y, label, bits, col, hi=()):
    f.text(20, y + 22, label, size=13, weight=700)
    f.cells(130, y, list(bits), w=30, h=30, col=col, hi=hi)
row(44, 'a      ', a, 'c')
row(80, 'b      ', b, 'c')
ops = [('a & b', ''.join('1' if x == y == '1' else '0' for x, y in zip(a, b)), 'both 1'),
       ('a | b', ''.join('1' if '1' in (x, y) else '0' for x, y in zip(a, b)), 'either 1'),
       ('a ^ b', ''.join('1' if x != y else '0' for x, y in zip(a, b)), 'different'),
       ('~a', ''.join('0' if x == '1' else '1' for x in a), 'flipped'),
       ('a >> 2', '00' + a[:6], 'shift right'),
       ('a << 1', a[1:] + '0', 'shift left')]
for i, (lab, bits, note) in enumerate(ops):
    y = 128 + i * 34
    row(y, lab, bits, 'f', hi=tuple(j for j, x in enumerate(bits) if x == '1'))
    f.text(380, y + 20, note, size=12, fill='mute')
x0 = 500
f.text(x0, 26, 'Precedence, highest first', size=14, weight=700, mono=False)
lv = [('() [] -> .  x++', 'k'), ('! ~ -x *p &x (cast) sizeof ++x', 'k'), ('*  /  %', 'c'), ('+  -', 'c'), ('<<  >>', 'c'),
      ('<  <=  >  >=', 'p'), ('==  !=', 'p'), ('&', 'f'), ('^', 'f'), ('|', 'f'), ('&&', 'ok'), ('||', 'ok'), ('?:', 'mute'), ('=  +=  -=  ...', 'mute'), (',', 'mute')]
for i, (t, col) in enumerate(lv):
    y = 42 + i * 19.5
    f.rect(x0, y, 330, 17, fill=col, stroke='none', op=.14, r=4)
    f.text(x0 + 8, y + 13, t, size=12)
f.text(x0, 336, 'a & mask == 0 means a & (mask == 0): use brackets', size=11.5, fill='bad')
f.save('f3-bits')
