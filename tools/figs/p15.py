from svg import Fig
f = Fig(920, 430)
f.text(20, 26, 'Speed comes from where the data is: near data is fast, and data used together should sit together', size=14, weight=700, mono=False)
f.text(20, 58, 'how long one read waits, roughly, in CPU cycles', size=13, weight=700, fill='p', mono=False)
rows = [('L1 cache', 4, '32 to 48 KB per core'), ('L2 cache', 14, 'about 1 MB per core'),
        ('L3 cache', 45, 'tens of MB, shared'), ('main memory', 250, 'gigabytes')]
for i, (name, cyc, size) in enumerate(rows):
    y = 74 + i * 30
    f.text(20, y + 15, name, size=12.5)
    w = max(4, cyc * 1.6)
    f.rect(130, y, w, 20, fill='p', stroke='p', op=.25, r=3)
    f.text(136 + w, y + 15, f'~{cyc}', size=12, fill='p')
    f.text(600, y + 15, size, size=12, fill='mute', mono=False)
f.text(20, 210, 'A cache miss to main memory costs as much as about a hundred simple instructions.', size=12.5, fill='mute', mono=False)
f.line(20, 228, 900, 228)
f.text(20, 254, 'one 64-byte cache line, when a loop only needs x', size=13, weight=700, mono=False)
f.text(20, 286, 'array of structs', size=12.5, fill='c', weight=700, mono=False)
aos = ['x', 'y', 'z', 'vx', 'vy', 'vz', 'm', 'id'] * 2
f.cells(150, 266, aos, w=46, h=32, col='c', size=12, hi=(0, 8))
f.text(20, 304, '8 of 64 bytes used', size=11.5, fill='c', mono=False)
f.text(20, 340, 'struct of arrays', size=12.5, fill='ok', weight=700, mono=False)
f.cells(150, 320, ['x'] * 16, w=46, h=32, col='ok', size=12, hi=tuple(range(16)))
f.text(20, 358, '64 of 64 bytes used', size=11.5, fill='ok', mono=False)
f.text(150, 380, 'Each line fetched from memory brings 16 useful x values instead of 2,', size=12.5, mono=False)
f.text(150, 400, 'and the loop over a plain float array is easy for the compiler to vectorise.', size=12.5, mono=False)
f.save('p15-cache')
