from svg import Fig
f = Fig(880, 320)
f.text(20, 26, 'Streams: your program talks to FILE objects, not to devices', size=14, weight=700, mono=False)
f.box(330, 120, 200, 80, 'your program', col='k', size=14, sub='printf, scanf, fgets ...')
srcs = [('keyboard / pipe', 'stdin', 60, 'c'), ('screen / pipe', 'stdout', 150, 'ok'), ('screen', 'stderr', 240, 'bad')]
for dev, nm, y, col in srcs:
    f.box(20, y - 20, 140, 40, dev, col='mute', size=12, weight=500)
    f.box(190, y - 18, 90, 36, nm, col=col, size=12)
    if nm == 'stdin':
        f.arrow(160, y, 188, y, stroke=col); f.arrow(280, y, 328, 140, stroke=col)
    else:
        f.arrow(188, y, 162, y, stroke=col); f.arrow(328, 175 if nm == 'stdout' else 190, 282, y, stroke=col)
f.text(190, 290, 'stdout is buffered; stderr is not', size=11.5, fill='mute')
f.box(590, 70, 110, 40, 'FILE *in', col='f', size=12)
f.box(590, 210, 110, 40, 'FILE *out', col='f', size=12)
f.box(750, 70, 110, 40, 'data.csv', col='mute', size=12, weight=500)
f.box(750, 210, 110, 40, 'report.txt', col='mute', size=12, weight=500)
f.arrow(750, 90, 702, 90, stroke='f'); f.arrow(590, 90, 532, 135, stroke='f')
f.arrow(532, 185, 588, 230, stroke='f'); f.arrow(702, 230, 748, 230, stroke='f')
f.text(645, 140, 'buffer', size=11, anchor='middle', fill='mute')
f.rect(600, 146, 90, 22, fill='f', stroke='f', op=.08, r=4, dash='3 3')
f.text(645, 162, '4 KB', size=11, anchor='middle', fill='mute')
f.text(590, 290, 'fopen -> read/write -> check -> fclose', size=12, fill='mute')
f.save('f8-streams')
