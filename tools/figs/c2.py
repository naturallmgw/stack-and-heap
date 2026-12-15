from svg import Fig
f = Fig(880, 330)
f.text(20, 26, 'Field order changes the size: padding keeps each field aligned', size=14, weight=700, mono=False)
def layout(y, title, cells, total):
    f.text(20, y, title, size=12.5, weight=700)
    x = 20
    for name, n, kind in cells:
        w = n * 24
        col = {'f': 'c', 'p': 'bad', 'g': 'mute'}[kind]
        f.rect(x, y + 10, w, 36, fill=col, stroke=col, op=.14 if kind != 'p' else .08, r=4, dash='4 3' if kind == 'p' else None)
        f.text(x + w / 2, y + 33, name, size=11, anchor='middle', fill='bad' if kind == 'p' else 'ink')
        x += w
    for i in range(0, total + 1, 4):
        f.text(20 + i * 24, y + 62, str(i), size=10, fill='mute', anchor='middle')
    f.text(20 + total * 24 + 14, y + 33, f'sizeof = {total}', size=12, weight=700)
layout(54, 'struct A { char tag; int count; char flag; };', [('tag', 1, 'f'), ('pad', 3, 'p'), ('count', 4, 'f'), ('flag', 1, 'f'), ('pad', 3, 'p')], 12)
layout(144, 'struct B { int count; char tag; char flag; };', [('count', 4, 'f'), ('tag', 1, 'f'), ('flag', 1, 'f'), ('pad', 2, 'p')], 8)
f.text(20, 244, 'A union stores one member at a time, in the same bytes', size=14, weight=700, mono=False)
f.rect(20, 260, 192, 36, fill='k', stroke='k', op=.12, r=4)
f.text(116, 283, 'double d (8 bytes)', size=11.5, anchor='middle')
f.rect(20, 300, 96, 24, fill='f', stroke='f', op=.12, r=4)
f.text(68, 316, 'int i (4)', size=11, anchor='middle')
f.text(240, 283, 'union { double d; int i; char s[8]; }  sizeof = 8', size=12)
f.text(240, 305, 'a tag field says which member is live: a tagged union', size=11.5, fill='mute')
f.save('c2-layout')
