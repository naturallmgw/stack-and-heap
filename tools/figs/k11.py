from svg import Fig
f = Fig(920, 552)
f.text(20, 26, 'The memory model: cache lines, ordering and a lock-free queue', size=14, weight=700, mono=False)

# --- top left: false sharing
f.text(20, 60, 'Two cores, one cache line', size=13, weight=700, mono=False)
f.box(20, 74, 130, 40, 'core 0', col='c', size=12, sub='adds to a')
f.box(290, 74, 130, 40, 'core 1', col='c', size=12, sub='adds to b')
f.box(20, 124, 130, 28, 'its L1 cache', col='line', size=11, weight=400)
f.box(290, 124, 130, 28, 'its L1 cache', col='line', size=11, weight=400)
LX, LY, LW = 120, 184, 25
f.text(LX, LY - 8, 'one 64-byte line', size=11, fill='mute', mono=False)
f.cells(LX, LY, ['a', 'b', '', '', '', '', '', ''], w=LW, h=28, col='bad', size=11, hi=(0, 1))
f.path(f'M 85 154 L 85 198 L {LX-3} 198', stroke='bad', arrow=True)
f.path(f'M 355 154 L 355 198 L {LX+8*LW+3} 198', stroke='bad', arrow=True)
f.text(20, 236, 'a and b are separate variables, but caches move whole lines. Each', size=11, fill='mute', mono=False)
f.text(20, 252, 'write takes the line from the other core: false sharing.', size=11, fill='mute', mono=False)

# --- top right: release / acquire
X0 = 480
f.text(X0, 60, 'Release and acquire: publishing data', size=13, weight=700, mono=False)
f.text(X0, 80, 'thread A (writer)', size=11, fill='mute', mono=False)
f.text(X0 + 230, 80, 'thread B (reader)', size=11, fill='mute', mono=False)
f.box(X0, 88, 190, 34, 'order.qty = 2;', col='line', size=11, weight=400)
f.box(X0, 136, 190, 34, 'ready.store(true, release)', col='k', size=11)
f.box(X0 + 230, 136, 190, 34, 'ready.load(acquire) == true', col='k', size=11)
f.box(X0 + 230, 184, 190, 34, 'reads order.qty: sees 2', col='ok', size=11, weight=400)
f.arrow(X0 + 95, 123, X0 + 95, 134)
f.arrow(X0 + 325, 171, X0 + 325, 182)
f.arrow(X0 + 191, 153, X0 + 228, 153, stroke='k', sw=2)
f.text(X0 + 95, 196, 'synchronises with', size=11, fill='k', anchor='middle', mono=False, italic=True)
f.path(f'M {X0+150} 186 L {X0+208} 158', stroke='k', dash='3 3')
f.text(X0, 236, 'Everything A wrote before the release is visible to B once the', size=11, fill='mute', mono=False)
f.text(X0, 252, 'acquire reads the value it stored. That is happens-before.', size=11, fill='mute', mono=False)

f.line(20, 266, 900, 266, stroke='line', sw=1)

# --- bottom left: store buffering
f.text(20, 296, 'Why seq_cst exists: store buffers', size=13, weight=700, mono=False)
for i, (st, ld, buf) in enumerate([('x.store(1)', 'r1 = y.load()  // 0', 'x = 1 waiting'),
                                   ('y.store(1)', 'r2 = x.load()  // 0', 'y = 1 waiting')]):
    x = 20 + i * 210
    f.rect(x, 310, 190, 58, fill='c', stroke='c', op=.10, r=8)
    f.text(x + 12, 332, st, size=11)
    f.text(x + 12, 354, ld, size=11)
    f.rect(x, 382, 190, 28, fill='p', stroke='p', op=.12, r=6)
    f.text(x + 95, 400, 'store buffer: ' + buf, size=11, anchor='middle', mono=False)
    f.line(x + 95, 411, x + 95, 426, stroke='p', dash='3 3', arrow=True)
f.rect(20, 428, 400, 28, fill='line', stroke='line', op=.25, r=6)
f.text(220, 446, 'memory still holds x = 0, y = 0', size=11, anchor='middle', mono=False)
f.text(20, 482, 'Each store sits in its own core\'s buffer while the load runs ahead,', size=11, fill='mute', mono=False)
f.text(20, 498, 'so both threads can read 0. Release and acquire allow this result.', size=11, fill='mute', mono=False)
f.text(20, 514, 'seq_cst forbids it: all seq_cst operations share one global order,', size=11, fill='mute', mono=False)
f.text(20, 530, 'and on x86 a seq_cst store uses a full barrier to drain the buffer.', size=11, fill='mute', mono=False)

# --- bottom right: SPSC ring
f.text(X0, 296, 'Build it: a single-producer, single-consumer ring', size=13, weight=700, mono=False)
CW = 52
f.cells(X0, 316, ['', '', '7', '8', '9', '10', '', ''], w=CW, h=34, col='ok', size=12, hi=(2, 3, 4, 5))
for idx, lab, col in [(2, 'head: consumer pops here', 'c'), (6, 'tail: producer pushes here', 'p')]:
    cx = X0 + idx * CW + CW / 2
    f.line(cx, 378, cx, 354, stroke=col, sw=2, arrow=True)
f.text(X0 + 2 * CW + CW / 2 - 8, 394, 'head: the consumer pops here', size=11, fill='c', mono=False)
f.text(X0 + 6 * CW + CW / 2 + 8, 412, 'tail: the producer pushes here', size=11, fill='p', anchor='end', mono=False)
f.box(X0, 428, 200, 44, 'head_, cached tail', col='c', size=11, sub='consumer\'s own cache line')
f.box(X0 + 220, 428, 200, 44, 'tail_, cached head', col='p', size=11, sub='producer\'s own cache line')
f.text(X0, 498, 'Each side writes only its own index, with a release store, and', size=11, fill='mute', mono=False)
f.text(X0, 514, 'reads the other one with acquire only when its cached copy says', size=11, fill='mute', mono=False)
f.text(X0, 530, 'the ring is full or empty. No locks, and no shared line to fight over.', size=11, fill='mute', mono=False)
f.save('k11-memory-model')
