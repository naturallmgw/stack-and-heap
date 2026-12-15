from svg import Fig
f = Fig(880, 350)
f.text(20, 26, 'Stack variables point into the heap', size=14, weight=700, mono=False)
# stack
f.text(20, 54, 'stack (main)', size=12, fill='mute')
f.box(20, 64, 170, 40, 'int *v', col='c', size=12, sub=None)
f.box(20, 114, 170, 40, 'size_t len = 3', col='c', size=12)
f.box(20, 164, 170, 40, 'char *name', col='c', size=12)
# heap
f.text(300, 54, 'heap', size=12, fill='mute')
f.rect(290, 62, 570, 150, fill='panel', stroke='line', r=10)
f.cells(310, 76, ['7', '3', '9', '?', '?'], w=46, h=34, col='ok')
f.text(310, 128, 'malloc(5 * sizeof(int))  20 bytes, 3 in use', size=11, fill='mute')
f.cells(310, 150, ['A', 'd', 'a', '\\0'], w=40, h=34, col='f')
f.text(310, 200, 'malloc(strlen("Ada") + 1)', size=11, fill='mute')
f.rect(620, 76, 220, 34, fill='bad', stroke='bad', op=.12, r=6, dash='5 4')
f.text(730, 98, 'freed block (gone)', size=11.5, anchor='middle', fill='bad')
f.rect(620, 150, 220, 34, fill='p', stroke='p', op=.12, r=6)
f.text(730, 172, 'leaked: no pointer left', size=11.5, anchor='middle', fill='p')
f.path('M190,84 C240,84 260,93 308,93', stroke='c', arrow=True, sw=2)
f.path('M190,184 C240,184 260,167 308,167', stroke='c', arrow=True, sw=2)
# lifecycle
f.text(20, 250, 'The life of one block', size=14, weight=700, mono=False)
steps = [('malloc / calloc', 'ok'), ('check for NULL', 'f'), ('use it', 'c'), ('realloc to grow', 'k'), ('free exactly once', 'ok'), ('p = NULL', 'mute')]
for i, (t, col) in enumerate(steps):
    x = 20 + i * 143
    f.box(x, 268, 128, 40, t, col=col, size=11.5)
    if i: f.arrow(x - 15, 288, x - 2, 288)
f.text(20, 334, 'Every malloc needs one free; after free the pointer dangles until you reset it.', size=12, fill='mute')
f.save('c1-heap')
