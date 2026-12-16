from svg import Fig
f = Fig(920, 440)
f.text(20, 26, 'A key-value store in layers: each one small, tested on its own, and replaceable', size=14, weight=700, mono=False)
# top row: request path
f.box(20, 50, 150, 60, 'a line of text', col='c', size=12.5, sub='"SET city Dhaka"')
f.arrow(174, 80, 206, 80)
f.box(210, 50, 160, 60, 'parse()', col='c', size=12.5, sub='expected<Command>')
f.arrow(374, 80, 406, 80)
f.box(410, 50, 150, 60, 'Engine', col='p', size=12.5, sub='runs one command')
f.arrow(564, 80, 596, 80)
f.box(600, 50, 300, 60, 'KV', col='p', size=12.5, sub='memory table + write-ahead log')
# KV internals
f.arrow(680, 114, 680, 146)
f.box(560, 150, 160, 60, 'std::map', col='ok', size=12.5, sub='answers reads')
f.arrow(820, 114, 820, 146)
f.box(740, 150, 160, 60, 'Storage&', col='f', size=12.5, sub='append, replace')
f.arrow(820, 214, 820, 236)
f.text(724, 254, 'MemoryStorage (tests)', size=11.5, fill='mute', mono=False)
f.text(724, 272, 'FileStorage (real disk)', size=11.5, fill='mute', mono=False)
# log record format
f.line(20, 296, 900, 296)
f.text(20, 322, 'one log record: written first, applied to memory second', size=13, weight=700, mono=False)
x = 20
for label, w, col in [('length', 90, 'c'), ('crc32', 90, 'w'), ('type', 60, 'p'), ('key length', 110, 'c'), ('key', 120, 'ok'), ('value length', 120, 'c'), ('value', 140, 'ok')]:
    f.box(x, 336, w - 4, 40, label, col=col, size=12, weight=400)
    x += w
f.text(20, 400, 'Recovery replays records in order and stops at the first one whose length or checksum is wrong:', size=12.5, mono=False)
f.text(20, 420, 'a crash can only damage the end of an append-only log, so what is left is always a state that really existed.', size=12.5, fill='mute', mono=False)
f.text(20, 160, 'the request path', size=12.5, fill='mute', mono=False)
f.lines(20, 184, ['every layer can be tested alone:', 'parse() has no I/O, Engine has no', 'terminal, KV takes any Storage'], size=12, mono=False)
f.save('p16-kvstore')
