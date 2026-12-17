from svg import Fig
f = Fig(920, 470)
f.text(20, 26, 'One process, one address space, made of pages', size=14, weight=700, mono=False)

# left: the address space, high addresses at the top
X, W = 40, 250
f.text(X, 52, 'Virtual address space (x86-64 Linux)', size=12, weight=700, mono=False)
f.text(X + W + 10, 72, 'high', size=10, fill='mute', mono=False)
f.text(X + W + 10, 446, 'low', size=10, fill='mute', mono=False)
regions = [
    # y, h, label, perm, col, note
    (62, 26, 'kernel', '----', 'line', 'not reachable from user code'),
    (96, 46, '[stack]', 'rw-', 'k', 'grows down'),
    (172, 54, 'libraries, big malloc', 'r-x / rw-', 'c', 'mmap area, grows down'),
    (262, 40, '[heap]', 'rw-', 'ok', 'grows up (brk)'),
    (318, 24, '.bss', 'rw-', 'f', 'zeroed globals'),
    (346, 24, '.data', 'rw-', 'f', 'initialised globals'),
    (374, 24, '.rodata', 'r--', 'f', 'constants, literals'),
    (402, 30, '.text', 'r-x', 'f', 'machine code'),
]
for y, h, lab, perm, col, note in regions:
    f.rect(X, y, W, h, fill=col, stroke=col, op=.14, r=4)
    f.text(X + 10, y + h / 2 + 4, lab, size=11, weight=700)
    f.text(X + W - 10, y + h / 2 + 4, perm, size=10, anchor='end', fill='mute')
    f.text(X + W + 44, y + h / 2 + 4, note, size=10, fill='mute', mono=False)
f.arrow(X + W / 2, 146, X + W / 2, 162, stroke='k')
f.arrow(X + W / 2, 230, X + W / 2, 246, stroke='c')
f.arrow(X + W / 2, 260, X + W / 2, 244, stroke='ok')
f.text(X + W / 2 + 10, 158, 'unmapped gap', size=9, fill='mute', mono=False)
f.rect(X - 14, 316, 8, 116, fill='f', stroke='f', op=.5, r=2)
f.text(X - 18, 456, 'from the program file', size=9, fill='f', mono=False)

# right: pages and the page table
R = 520
f.line(500, 48, 500, 450, stroke='line', sw=1)
f.text(R, 52, 'Every region is a run of 4 KB pages', size=12, weight=700, mono=False)
f.text(R, 72, 'The page table maps each virtual page to a', size=10, fill='mute', mono=False)
f.text(R, 86, 'physical frame, with its own r, w and x bits.', size=10, fill='mute', mono=False)
f.text(R, 112, 'virtual pages', size=10, fill='mute', mono=False)
f.text(R + 260, 112, 'RAM frames', size=10, fill='mute', mono=False)
vp = [('rw-', 'ok', 2), ('rw-', 'ok', 0), ('rw-', 'line', None), ('r-x', 'f', 3), ('---', 'bad', None)]
for i, (perm, col, frame) in enumerate(vp):
    y = 122 + i * 40
    f.box(R, y, 96, 30, perm, col=col, size=11)
    if frame is not None:
        fy = 122 + frame * 40
        f.arrow(R + 98, y + 15, R + 258, fy + 15, stroke=col)
for j in range(5):
    y = 122 + j * 40
    used = j in (0, 2, 3)
    f.rect(R + 260, y, 110, 30, fill='k' if used else 'none', stroke='k', op=.12, r=4)
    f.text(R + 315, y + 19, 'frame %d' % j, size=10, anchor='middle', fill='ink' if used else 'mute')
f.text(R + 104, 222, 'not touched yet: no frame', size=9, fill='mute', mono=False)
f.text(R + 104, 302, 'guard page: any access faults', size=9, fill='bad', mono=False)

f.text(R, 344, 'Touching a page with no frame is a page fault:', size=10, mono=False)
f.text(R, 358, 'the kernel finds a frame and the program carries on.', size=10, mono=False)
f.text(R, 372, 'Breaking the r, w or x bits is a segfault.', size=10, mono=False)
f.box(R, 392, 370, 46, 'ASLR: each run, the kernel slides', col='p', size=11, weight=400,
      sub='the stack, heap, libraries and a PIE program')
f.save('k3-memory-map')
