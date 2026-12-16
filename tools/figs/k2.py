from svg import Fig
f = Fig(920, 520)
f.text(20, 26, 'Linking: match names, patch holes, leave some for the loader', size=14, weight=700, mono=False)
f.text(20, 56, 'At link time', size=12.5, weight=700, fill='mute', mono=False)

def card(x, y, w, h, title, rows, col):
    f.rect(x, y, w, h, fill=col, stroke=col, op=.08)
    f.text(x + 14, y + 24, title, size=14, weight=700)
    for i, (t, fill) in enumerate(rows):
        f.text(x + 14, y + 50 + i * 20, t, size=12.5, fill=fill)

card(20, 70, 220, 150, 'main.o', [('T main', 'ok'), ('U mean', 'bad'), ('U stddev', 'bad'),
                                  ('U stats_calls', 'bad'), ('U printf', 'bad')], 'c')
card(20, 236, 220, 130, 'stats.o', [('T mean', 'ok'), ('T stddev', 'ok'), ('B stats_calls', 'ok'),
                                     ('U sqrt', 'bad')], 'c')
f.text(130, 386, 'T, B: defined here   U: needed', size=11, fill='mute', anchor='middle')

f.box(290, 180, 160, 72, 'ld', 'p', size=15, sub='matches every U to a T')
f.arrow(242, 150, 290, 200)
f.arrow(242, 300, 290, 236)
f.arrow(452, 216, 506, 216)

# the executable
f.rect(510, 70, 220, 296, fill='k', stroke='k', op=.08)
f.text(524, 94, 'app (executable)', size=14, weight=700)
secs = [('.text', 'main, mean, stddev: calls patched'), ('.plt', 'printf@plt, sqrt@plt stubs'),
        ('.got', 'one slot each, empty in the file'), ('.data / .bss', 'stats_calls')]
for i, (name, what) in enumerate(secs):
    y = 108 + i * 62
    f.rect(524, y, 192, 50, fill='k', stroke='k', op=.16 if name == '.got' else .06, r=6)
    f.text(536, y + 21, name, size=13, weight=700)
    f.text(536, y + 39, what, size=10.5, fill='mute')

# shared libraries
f.box(770, 110, 130, 56, 'libc.so.6', 'dim', size=13, sub='printf, puts')
f.box(770, 250, 130, 56, 'libm.so.6', 'dim', size=13, sub='sqrt, cos')
f.arrow(718, 240, 770, 150, dash='5 4')
f.arrow(718, 250, 770, 272, dash='5 4')
f.text(835, 196, 'ld.so fills', size=11, fill='mute', anchor='middle')
f.text(835, 211, 'the slots', size=11, fill='mute', anchor='middle')
f.text(835, 226, 'at load time', size=11, fill='mute', anchor='middle')

# run time
f.line(20, 404, 900, 404)
f.text(20, 430, 'At run time: one call to printf', size=12.5, weight=700, fill='mute', mono=False)
steps = [('main', 'call printf@plt', 'c'), ('printf@plt', 'jmp *[GOT slot]', 'k'),
         ('GOT slot', "printf's address", 'k'), ('printf', 'in libc.so.6', 'dim')]
for i, (a, b, col) in enumerate(steps):
    x = 20 + i * 228
    f.box(x, 444, 196, 52, a, col, size=13, sub=b)
    if i < 3: f.arrow(x + 198, 470, x + 226, 470)
f.save('k2-linking')
