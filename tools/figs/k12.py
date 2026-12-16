from svg import Fig
f = Fig(920, 560)
f.text(20, 26, 'Optimisation and the compiler: passes, inlining, aliasing and SIMD', size=14, weight=700, mono=False)

# --- top left: the optimisation pipeline
f.text(20, 60, 'One function, many passes', size=13, weight=700, mono=False)
steps = [('source', 'line'), ('IR', 'c'), ('passes', 'k'), ('machine code', 'p')]
x = 20
for i, (lab, col) in enumerate(steps):
    w = 120 if lab == 'machine code' else 84
    f.box(x, 74, w, 34, lab, col=col, size=11)
    if i < len(steps) - 1: f.arrow(x + w + 2, 91, x + w + 16, 91)
    x += w + 18
f.text(20, 136, 'At -O2 GCC runs over a hundred passes on its IR, among them:', size=11, fill='mute', mono=False)
for i, t in enumerate(['inline small and single-use functions',
                       'propagate and fold constants',
                       'delete code whose result is never used',
                       'hoist work out of loops, vectorise loops']):
    f.text(32, 158 + i * 18, '• ' + t, size=11, mono=False)
f.text(20, 244, 'The only rule: output and volatile accesses must be the same (as-if).', size=11, fill='mute', mono=False)

# --- top right: inlining
X0 = 480
f.text(X0, 60, 'Inlining opens the door to everything else', size=13, weight=700, mono=False)
f.box(X0, 74, 190, 52, 'helper(10) + helper(20)', col='line', size=11, weight=400, sub='two calls')
f.box(X0 + 230, 74, 190, 52, 'helper(v) = v * 3 + 2', col='line', size=11, weight=400, sub='a small static function')
f.arrow(X0 + 95, 128, X0 + 95, 150)
f.box(X0, 152, 190, 34, '(10*3 + 2) + (20*3 + 2)', col='k', size=11, weight=400)
f.arrow(X0 + 95, 188, X0 + 95, 202)
f.box(X0, 204, 190, 30, 'mov edx, 94', col='ok', size=11)
f.text(X0 + 205, 172, 'copy the body in', size=11, fill='k', mono=False)
f.text(X0 + 205, 223, 'then fold constants', size=11, fill='ok', mono=False)
f.text(X0 + 205, 244, 'No call, no arithmetic left.', size=11, fill='mute', mono=False)

f.line(20, 262, 900, 262, stroke='line', sw=1)

# --- bottom left: aliasing
f.text(20, 292, 'Aliasing: can two pointers reach the same int?', size=13, weight=700, mono=False)
f.text(20, 314, 'add_twice(int* total, const int* step)', size=11)
for i, (lab, col, hi) in enumerate([('separate', 'c', ()), ('total == step', 'bad', (1,))]):
    y = 330 + i * 64
    f.text(20, y + 22, lab, size=11, fill='mute', mono=False)
    f.cells(130, y, ['', '10', '3', ''] if i == 0 else ['', '10', '', ''], w=44, h=32, col=col, size=11, hi=(1, 2) if i == 0 else (1,))
    if i == 0:
        f.text(130 + 66, y + 48, 'total', size=10, fill='c', anchor='middle')
        f.text(130 + 110, y + 48, 'step', size=10, fill='c', anchor='middle')
    else:
        f.text(130 + 66, y + 48, 'total and step', size=10, fill='bad', anchor='middle')
f.text(330, 340, 'If they might overlap,', size=11, mono=False)
f.text(330, 356, 'every store to *total', size=11, mono=False)
f.text(330, 372, 'forces *step to be', size=11, mono=False)
f.text(330, 388, 'read again.', size=11, mono=False)
f.text(20, 470, '__restrict promises no overlap: load *step once, keep it in a register.', size=11, fill='mute', mono=False)
f.text(20, 486, 'Strict aliasing: an int* and a float* are assumed never to meet.', size=11, fill='mute', mono=False)

# --- bottom right: vectorisation
f.text(X0, 292, 'Vectorisation: one instruction, four floats', size=13, weight=700, mono=False)
f.text(X0, 316, 'scalar: mulss, addss', size=11, fill='mute', mono=False)
f.cells(X0 + 150, 302, ['a0', 'a1', 'a2', 'a3'], w=44, h=26, col='line', size=11, hi=(0,))
f.text(X0 + 340, 320, '1 per step', size=11, fill='mute', mono=False)
f.text(X0, 360, 'SIMD: mulps, addps', size=11, fill='mute', mono=False)
f.cells(X0 + 150, 346, ['a0', 'a1', 'a2', 'a3'], w=44, h=26, col='k', size=11, hi=(0, 1, 2, 3))
f.text(X0 + 340, 364, '4 per step', size=11, fill='k', mono=False)
f.rect(X0 + 146, 342, 184, 34, stroke='k', r=6, sw=2)
f.text(X0 + 238, 394, 'one 16-byte xmm register', size=10, fill='k', anchor='middle', mono=False)
f.text(X0, 424, 'The vectoriser needs: a countable loop, no overlap between', size=11, fill='mute', mono=False)
f.text(X0, 440, 'input and output (or a run-time check), and operations it may', size=11, fill='mute', mono=False)
f.text(X0, 456, 'reorder. Integer sums qualify. Float sums round differently in', size=11, fill='mute', mono=False)
f.text(X0, 472, 'another order, so they need -ffast-math or your own four lanes.', size=11, fill='mute', mono=False)

f.save('k12-optimisation')
