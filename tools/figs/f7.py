from svg import Fig
f = Fig(880, 340)
f.text(20, 26, 'A pointer holds an address', size=14, weight=700, mono=False)
def var(x, y, name, val, addr, col):
    f.text(x, y - 8, name, size=12, weight=700)
    f.rect(x, y, 150, 40, fill=col, stroke=col, op=.12)
    f.text(x + 75, y + 25, val, size=13, anchor='middle')
    f.text(x + 75, y + 56, addr, size=11, anchor='middle', fill='mute')
var(20, 60, 'int x', '42', '0x7ffc10', 'c')
var(220, 60, 'int *p = &x', '0x7ffc10', '0x7ffc18', 'p')
var(420, 60, 'int **pp = &p', '0x7ffc18', '0x7ffc20', 'k')
f.path('M220,80 C200,80 190,80 172,80', stroke='p', arrow=True, sw=2)
f.path('M420,80 C400,80 390,80 372,80', stroke='k', arrow=True, sw=2)
f.text(20, 150, '*p is x (42)    **pp is x (42)    *pp is p', size=12.5)
f.text(20, 170, 'p = &x takes an address; *p follows one', size=12, fill='mute')
f.text(620, 26, 'const placement', size=14, weight=700, mono=False)
rows = [('const int *p', 'can\'t change *p', 'can move p'), ('int *const p', 'can change *p', 'can\'t move p'), ('const int *const p', 'neither', '')]
for i, (d, a, b) in enumerate(rows):
    y = 48 + i * 40
    f.rect(620, y, 250, 32, fill='f', stroke='none', op=.12, r=6)
    f.text(630, y + 14, d, size=12, weight=700)
    f.text(630, y + 28, (a + ('; ' + b if b else '')), size=10.5, fill='mute')
f.text(20, 214, 'Pointer arithmetic moves in whole elements', size=14, weight=700, mono=False)
vals = ['10', '20', '30', '40', '50', '60']
f.cells(20, 236, vals, w=72, h=40, col='c', hi=(2,), labels=['a+0', 'a+1', 'a+2', 'a+3', 'a+4', 'a+5'])
for i in range(7): f.text(20 + i * 72, 306, f'{0x1000 + 4*i:#x}', size=10.5, fill='mute')
f.box(500, 236, 70, 40, 'p', col='p', size=13)
f.path('M535,236 C535,210 200,205 200,234', stroke='p', arrow=True, sw=2)
f.text(590, 252, 'p = a + 2', size=12.5)
f.text(590, 270, 'p + 1 adds sizeof(int) = 4 bytes', size=12, fill='mute')
f.text(590, 288, 'p[1] == *(p + 1) == 40', size=12.5)
f.text(590, 306, 'end - begin = element count', size=12, fill='mute')
f.save('f7-pointers')
