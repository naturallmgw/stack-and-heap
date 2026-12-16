from svg import Fig
f = Fig(920, 560)
f.text(20, 26, 'A call stack on x86-64: frames linked by saved rbp', size=14, weight=700, mono=False)
f.text(24, 54, 'higher addresses', size=11, fill='mute')
f.arrow(24, 70, 24, 500)
f.text(24, 528, 'lower addresses: the stack grows this way', size=11, fill='mute')

X, W = 96, 280
rows = [
    # (label, colour, height, frame tag)
    ("main's locals", 'c', 34, None),
    ('arg 8, arg 7 (if any)', 'dim', 30, None),
    ('return address into main', 'f', 30, None),
    ("saved rbp (main's)", 'k', 30, 'mid'),
    ("middle's locals: t, spilled a, b", 'c', 44, None),
    ('return address into middle', 'f', 30, None),
    ("saved rbp (middle's)", 'k', 30, 'leaf'),
    ("leaf's locals y, x: in the red zone", 'c', 40, None),
    ('rest of the 128-byte red zone', 'dim', 34, None),
]
y = 70
pos = {}
for label, col, h, tag in rows:
    f.rect(X, y, W, h, fill=col, stroke=col, op=.10 if col != 'dim' else .05, r=3,
           dash='4 3' if 'red zone' in label else None)
    f.text(X + 12, y + h / 2 + 4.5, label, size=12)
    if tag: pos[tag] = y + h / 2
    y += h + 2

# frame braces
def brace(y1, y2, name):
    f.path(f'M{X + W + 8},{y1} h8 V{y2} h-8', stroke='mute')
    f.text(X + W + 24, (y1 + y2) / 2 + 4, name, size=12, weight=700)
brace(70, 136, "main's frame")
brace(138, 246, "middle's frame")
brace(248, 310, "leaf's frame")

# rbp / rsp pointers
f.text(X - 6, pos['leaf'] - 3, 'rbp', size=12, weight=700, anchor='end', fill='k')
f.text(X - 6, pos['leaf'] + 11, '= rsp', size=12, weight=700, anchor='end', fill='p')
f.path(f'M{X + W - 40},{pos["leaf"]} C{X + W + 20},{pos["leaf"] - 30} {X + W + 20},{pos["mid"] + 30} {X + W - 40},{pos["mid"] + 4}',
       stroke='k', arrow=True)
f.text(X + 12, 410, 'leaf calls nothing, so it never moves rsp:', size=11, fill='mute')
f.text(X + 12, 426, 'its locals sit below rsp, where no signal', size=11, fill='mute')
f.text(X + 12, 442, 'handler or interrupt is allowed to write', size=11, fill='mute')

# right: the rules
RX = 488
f.text(RX, 70, 'Who goes where', size=13, weight=700, mono=False)
table = [('', 'System V (Linux, macOS)', 'Windows x64'),
         ('int args', 'rdi rsi rdx rcx r8 r9', 'rcx rdx r8 r9'),
         ('float args', 'xmm0 to xmm7', 'xmm0 to xmm3'),
         ('return', 'rax (rdx), xmm0', 'rax, xmm0'),
         ('callee-saved', 'rbx rbp r12-r15', '+ rdi rsi xmm6-15'),
         ('extra', '128-byte red zone', '32-byte shadow space')]
for i, (a, b, c_) in enumerate(table):
    yy = 98 + i * 28
    if i: f.line(RX, yy - 18, RX + 420, yy - 18)
    f.text(RX, yy, a, size=11.5, fill='mute')
    f.text(RX + 92, yy, b, size=11.5, weight=700 if i == 0 else 400)
    f.text(RX + 262, yy, c_, size=11.5, weight=700 if i == 0 else 400)

f.text(RX, 290, 'Every call', size=13, weight=700, mono=False)
steps = [('call', 'push the return address, jump', 'f'),
         ('push rbp; mov rsp, rbp', 'link the new frame', 'k'),
         ('sub N, rsp', 'room for locals, rsp kept 16-aligned', 'c'),
         ('leave; ret', 'unlink, pop the return address', 'p')]
for i, (a, b, col) in enumerate(steps):
    yy = 304 + i * 56
    f.box(RX, yy, 420, 46, a, col, size=12.5, sub=b)
f.save('k4-stack')
