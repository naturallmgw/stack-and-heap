from svg import Fig
f = Fig(880, 330)
def flow(x, title, col, steps):
    f.text(x + 95, 24, title, size=14, weight=700, anchor='middle', mono=False)
    y = 40
    for kind, label in steps:
        if kind == 'box':
            f.box(x + 20, y, 150, 36, label, col=col, size=12, weight=500)
        elif kind == 'test':
            cx, cy = x + 95, y + 22
            f.path(f'M{cx},{cy-22} L{cx+75},{cy} L{cx},{cy+22} L{cx-75},{cy} Z', stroke=col, fill=col)
            f.add(f'<path d="M{cx},{cy-22} L{cx+75},{cy} L{cx},{cy+22} L{cx-75},{cy} Z" fill="var(--{col})" fill-opacity=".12" stroke="none"/>')
            f.text(cx, cy + 4, label, size=12, anchor='middle', weight=700)
        y += 62 if kind == 'test' else 56
    return y
# if / else
x = 0
f.text(95, 24, 'if / else', size=14, weight=700, anchor='middle', mono=False)
f.path('M95,40 L170,62 L95,84 L20,62 Z', stroke='f'); f.text(95, 66, 'cond?', size=12, anchor='middle', weight=700)
f.arrow(55, 74, 40, 120); f.arrow(135, 74, 150, 120)
f.text(30, 104, 'true', size=11, fill='ok'); f.text(140, 104, 'false', size=11, fill='bad')
f.box(0, 120, 80, 36, 'then', col='f', size=12); f.box(110, 120, 80, 36, 'else', col='f', size=12)
f.arrow(40, 156, 90, 200); f.arrow(150, 156, 100, 200)
f.box(45, 200, 100, 36, 'after', col='mute', size=12, weight=500)
# while
x0 = 230
f.text(x0 + 80, 24, 'while', size=14, weight=700, anchor='middle', mono=False)
f.path(f'M{x0+80},40 L{x0+155},62 L{x0+80},84 L{x0+5},62 Z', stroke='c'); f.text(x0 + 80, 66, 'cond?', size=12, anchor='middle', weight=700)
f.arrow(x0 + 80, 84, x0 + 80, 120); f.text(x0 + 86, 106, 'true', size=11, fill='ok')
f.box(x0 + 30, 120, 100, 36, 'body', col='c', size=12)
f.path(f'M{x0+30},138 L{x0},138 L{x0},62 L{x0+3},62', stroke='mute', arrow=True)
f.path(f'M{x0+155},62 L{x0+175},62 L{x0+175},218 L{x0+132},218', stroke='mute', arrow=True); f.text(x0 + 150, 52, 'false', size=11, fill='bad')
f.box(x0 + 30, 200, 100, 36, 'after', col='mute', size=12, weight=500)
f.text(x0 + 80, 262, 'may run 0 times', size=11.5, anchor='middle', fill='mute')
# do while
x0 = 450
f.text(x0 + 80, 24, 'do ... while', size=14, weight=700, anchor='middle', mono=False)
f.box(x0 + 30, 40, 100, 36, 'body', col='p', size=12)
f.arrow(x0 + 80, 76, x0 + 80, 100)
f.path(f'M{x0+80},100 L{x0+155},122 L{x0+80},144 L{x0+5},122 Z', stroke='p'); f.text(x0 + 80, 126, 'cond?', size=12, anchor='middle', weight=700)
f.path(f'M{x0+5},122 L{x0-8},122 L{x0-8},58 L{x0+28},58', stroke='mute', arrow=True); f.text(x0 - 4, 96, 'true', size=11, fill='ok', anchor='end')
f.arrow(x0 + 80, 144, x0 + 80, 200); f.text(x0 + 86, 176, 'false', size=11, fill='bad')
f.box(x0 + 30, 200, 100, 36, 'after', col='mute', size=12, weight=500)
f.text(x0 + 80, 262, 'always runs at least once', size=11.5, anchor='middle', fill='mute')
# for
x0 = 680
f.text(x0 + 95, 24, 'for (init; cond; step)', size=14, weight=700, anchor='middle', mono=False)
f.box(x0 + 45, 40, 100, 30, 'init', col='k', size=12)
f.arrow(x0 + 95, 70, x0 + 95, 86)
f.path(f'M{x0+95},86 L{x0+170},106 L{x0+95},126 L{x0+20},106 Z', stroke='k'); f.text(x0 + 95, 110, 'cond?', size=12, anchor='middle', weight=700)
f.arrow(x0 + 95, 126, x0 + 95, 146)
f.box(x0 + 45, 146, 100, 30, 'body', col='k', size=12)
f.arrow(x0 + 95, 176, x0 + 95, 192)
f.box(x0 + 45, 192, 100, 30, 'step', col='k', size=12)
f.path(f'M{x0+45},207 L{x0+10},207 L{x0+10},106 L{x0+18},106', stroke='mute', arrow=True)
f.path(f'M{x0+170},106 L{x0+190},106 L{x0+190},262 L{x0+147},262', stroke='mute', arrow=True)
f.box(x0 + 45, 245, 100, 32, 'after', col='mute', size=12, weight=500)
f.text(440, 318, 'break jumps to "after"; continue jumps to the test (while) or to "step" (for)', size=12, anchor='middle', fill='mute')
f.save('f4-flow')
