from svg import Fig
f = Fig(920, 470)
f.text(20, 26, 'Same job, different memory: how the standard containers lay out their elements', size=14, weight=700, mono=False)
# vector
f.text(20, 62, 'vector', size=13, weight=700, fill='c')
f.cells(120, 44, ['3', '1', '4', '1', '5', '', ''], w=40, h=30, col='c')
f.text(410, 64, 'one block, size 5, capacity 7: fast scans, push_back', size=12, fill='mute', mono=False)
f.text(410, 80, 'may move everything (iterators invalidated)', size=12, fill='mute', mono=False)
# deque
f.text(20, 128, 'deque', size=13, weight=700, fill='c')
f.cells(120, 110, ['', '3', '1'], w=34, h=30, col='c')
f.cells(240, 110, ['4', '1', '5'], w=34, h=30, col='c')
f.cells(360, 110, ['9', '', ''], w=34, h=30, col='c')
f.text(480, 130, 'fixed-size chunks: cheap push at both ends', size=12, fill='mute', mono=False)
# list
f.text(20, 194, 'list', size=13, weight=700, fill='k')
for i, v in enumerate(['3', '1', '4', '1']):
    x = 120 + i * 90
    f.box(x, 176, 56, 30, v, 'k', size=12)
    if i < 3: f.arrow(x + 56, 191, x + 88, 191)
f.text(480, 196, 'separate nodes, two pointers each: insert anywhere', size=12, fill='mute', mono=False)
f.text(480, 212, 'without moving others, but slow to walk', size=12, fill='mute', mono=False)
# map
f.text(20, 268, 'map / set', size=13, weight=700, fill='p')
f.box(250, 240, 70, 28, 'Dhaka', 'p', size=11)
f.box(150, 290, 70, 28, 'Bogura', 'p', size=11)
f.box(350, 290, 70, 28, 'Sylhet', 'p', size=11)
f.line(272, 268, 196, 290); f.line(298, 268, 374, 290)
f.text(480, 270, 'balanced tree kept in key order: find in log n,', size=12, fill='mute', mono=False)
f.text(480, 286, 'iterate in sorted order', size=12, fill='mute', mono=False)
# unordered_map
f.text(20, 360, 'unordered_map', size=13, weight=700, fill='f')
f.cells(150, 342, ['0', '1', '2', '3', '4'], w=40, h=30, col='f')
f.box(172, 396, 76, 26, 'Khulna', 'f', size=11)
f.box(268, 396, 76, 26, 'Barishal', 'f', size=11)
f.box(368, 396, 76, 26, 'Rangpur', 'f', size=11)
f.arrow(210, 372, 210, 394); f.arrow(248, 409, 266, 409); f.arrow(330, 372, 400, 394)
f.text(480, 362, 'hash table: key -> bucket number -> short chain', size=12, fill='mute', mono=False)
f.text(480, 378, 'find in constant time on average, no order', size=12, fill='mute', mono=False)
f.text(480, 420, 'Algorithms like std::sort and std::find work on', size=12, mono=False)
f.text(480, 436, 'all of them through iterators, a common interface', size=12, mono=False)
f.text(480, 452, 'that hides these differences.', size=12, mono=False)
f.save('p7-containers')
