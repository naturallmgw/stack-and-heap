from svg import Fig
f = Fig(860, 330)
f.text(20, 26, 'Bytes each type takes on 64-bit Linux and macOS', size=14, weight=700, mono=False)
rows = [('char', 1, 'f'), ('short', 2, 'f'), ('int', 4, 'c'), ('long', 8, 'c'), ('long long', 8, 'c'),
        ('float', 4, 'p'), ('double', 8, 'p'), ('void *', 8, 'k')]
for i, (n, b, col) in enumerate(rows):
    y = 48 + i * 33
    f.text(20, y + 19, n, size=13, weight=700)
    f.cells(110, y, [''] * b, w=30, h=24, col=col)
    f.text(110 + b * 30 + 10, y + 17, f'{b} byte' + ('s' if b > 1 else ''), size=12, fill='mute')
f.text(20, 318, 'Windows keeps long at 4 bytes. Only char = 1 is fixed by the standard.', size=12, fill='mute', mono=False)
# right: one byte, two readings
x0 = 470
f.text(x0, 26, 'One byte, two readings', size=14, weight=700, mono=False)
f.cells(x0, 52, list('11111111'), w=40, h=34, col='c', labels=['2⁷', '2⁶', '2⁵', '2⁴', '2³', '2²', '2¹', '2⁰'])
f.text(x0, 132, 'unsigned char → 255', size=13, weight=700, fill='c')
f.text(x0 + 200, 132, 'signed char → -1', size=13, weight=700, fill='p')
f.text(x0, 154, 'Two\'s complement: the top bit counts as -128', size=12, fill='mute', mono=False)
f.cells(x0, 178, list('01111111'), w=40, h=34, col='f')
f.text(x0, 232, '127 + 1 as unsigned char  → 128', size=12.5)
f.text(x0, 252, '255 + 1 as unsigned char  → 0   (wraps, defined)', size=12.5)
f.text(x0, 272, 'INT_MAX + 1 as int        → undefined behaviour', size=12.5, fill='bad')
f.text(x0, 300, 'Unsigned arithmetic wraps; signed overflow is a bug.', size=12, fill='mute', mono=False)
f.save('f2-types')
