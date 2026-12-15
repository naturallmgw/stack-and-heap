from svg import Fig
f = Fig(880, 330)
f.text(20, 26, 'Each call gets its own frame: fact(3)', size=14, weight=700, mono=False)
frames = [('main', 'r = ?'), ('fact(3)', 'n = 3'), ('fact(2)', 'n = 2'), ('fact(1)', 'n = 1')]
for i, (nm, v) in enumerate(frames):
    y = 250 - i * 52
    col = 'k' if i == 0 else 'c'
    f.rect(30, y, 220, 44, fill=col, stroke=col, op=.12 + .05 * i)
    f.text(46, y + 27, nm, size=13, weight=700)
    f.text(160, y + 27, v, size=13)
    if i: f.text(262, y + 27, 'returns ' + ['', '3 * 2', '2 * 1', '1'][i], size=12, fill='mute')
f.arrow(18, 270, 18, 100, stroke='c'); f.text(12, 96, 'grows', size=11, fill='c', anchor='middle')
f.text(30, 318, 'Frames pop in reverse order: 1, then 2, then 6.', size=12, fill='mute')
x0 = 440
f.text(x0, 26, 'Where a variable lives, and for how long', size=14, weight=700, mono=False)
rows = [('automatic (local)', 'int n;', 'stack frame', 'from { to }', 'c'),
        ('static local', 'static int calls;', 'data segment', 'whole program', 'f'),
        ('global, file scope', 'int total;', 'data segment', 'whole program', 'f'),
        ('static global', 'static int seed;', 'data, this file only', 'whole program', 'p'),
        ('parameter', 'int f(int x)', 'stack / register', 'one call', 'c')]
f.text(x0, 56, 'kind', size=11, fill='mute'); f.text(x0 + 150, 56, 'example', size=11, fill='mute'); f.text(x0 + 300, 56, 'lifetime', size=11, fill='mute')
for i, (k, ex, where, life, col) in enumerate(rows):
    y = 66 + i * 46
    f.rect(x0, y, 430, 38, fill=col, stroke='none', op=.12, r=6)
    f.text(x0 + 10, y + 16, k, size=12, weight=700)
    f.text(x0 + 10, y + 31, where, size=11, fill='mute')
    f.text(x0 + 150, y + 24, ex, size=12)
    f.text(x0 + 300, y + 24, life, size=11.5)
f.text(x0, 318, 'Scope = where a name is visible. Lifetime = how long the object exists.', size=12, fill='mute')
f.save('f5-frames')
