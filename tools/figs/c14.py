from svg import Fig
f = Fig(880, 500)
f.text(20, 26, 'Inside the Tally interpreter: three passes over the program, one arena under them', size=14, weight=700, mono=False)
y = 52
stages = [(20, 'source text', 'k', 'let x = 1 + 2 * 3'), (240, 'lexer', 'f', 'characters to tokens'),
          (460, 'parser', 'c', 'tokens to a tree'), (680, 'evaluator', 'p', 'walks the tree')]
for x, name, col, sub in stages:
    f.box(x, y, 180, 62, name, col, size=13.5, sub=sub)
for x in (200, 420, 640):
    f.arrow(x, y + 31, x + 38, y + 31)
# tokens strip
f.text(20, 160, 'tokens', size=12, fill='mute', mono=False)
toks = ['LET', 'NAME x', 'ASSIGN', 'NUM 1', 'PLUS', 'NUM 2', 'STAR', 'NUM 3', 'NEWLINE']
tx = 20
for t in toks:
    w = 16 + len(t) * 7.6
    f.rect(tx, 170, w, 28, fill='f', stroke='f', op=.12, r=5)
    f.text(tx + w / 2, 189, t, size=11.5, anchor='middle')
    tx += w + 6
# tree
f.text(20, 236, 'tree', size=12, fill='mute', mono=False)
def node(x, y, label, col='c'):
    f.circle(x, y, 20, fill='none', stroke=col)
    f.text(x, y + 4.5, label, size=12, anchor='middle', weight=700)
pts = {'let': (150, 262), '+': (150, 322), '1': (100, 382), '*': (200, 382), '2': (160, 442), '3': (240, 442)}
for a, b in [('let', '+'), ('+', '1'), ('+', '*'), ('*', '2'), ('*', '3')]:
    (x1, y1), (x2, y2) = pts[a], pts[b]
    f.line(x1, y1 + 20, x2, y2 - 20)
for k, (x, yy) in pts.items():
    node(x, yy, k)
f.text(178, 266, 'x', size=12.5)
f.text(260, 386, '* sits lower, so it runs first', size=11.5, fill='mute', mono=False)
# arena
f.rect(330, 236, 250, 150, fill='k', stroke='k', op=.06, r=10)
f.text(345, 260, 'arena', size=13, weight=700)
for i in range(3):
    f.rect(345 + i * 76, 272, 68, 60, fill='k', stroke='k', op=.12, r=5)
    f.text(379 + i * 76, 306, f'block {i + 1}', size=11, anchor='middle')
f.text(345, 356, 'every token and node lives here', size=11.5, fill='mute', mono=False)
f.text(345, 374, 'one call frees it all at the end', size=11.5, fill='mute', mono=False)
# variables and output
f.rect(620, 236, 240, 150, fill='p', stroke='p', op=.06, r=10)
f.text(635, 260, 'evaluator state', size=13, weight=700)
f.cells(635, 274, ['x', '7'], w=60, h=30, col='p')
f.text(635, 330, 'variables: name and int64_t value', size=11.5, fill='mute', mono=False)
f.text(635, 350, 'every + - * checked for overflow', size=11.5, fill='mute', mono=False)
f.text(635, 370, 'a step limit stops endless loops', size=11.5, fill='mute', mono=False)
# error path
f.path('M 860 100 C 874 110, 874 130, 874 200 L 874 420 C 874 470, 600 486, 300 486', stroke='bad', arrow=True, dash='5 4')
f.text(590, 478, 'any error: fail() prints the line number, longjmp back to main, free the arena', size=11.5, fill='bad', anchor='middle', mono=False)
f.save('c14-interpreter')
