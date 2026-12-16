from svg import Fig
f = Fig(920, 552)
f.text(20, 26, 'Templates and the library underneath: copies, buffers and lookup', size=14, weight=700, mono=False)

# --- top left: instantiation
f.text(20, 60, 'One template, one copy of code per type', size=13, weight=700, mono=False)
f.box(20, 74, 400, 50, 'template <class T> T biggest(T a, T b)', col='k', size=12, sub='one definition, in a header')
xs = [20, 158, 296]
names = [('biggest<int>', 'its own code'), ('biggest<double>', 'its own code'), ('biggest<string>', 'its own code')]
for x, (a, b) in zip(xs, names):
    f.box(x, 158, 124, 50, a, col='c', size=12, sub=b)
    f.arrow(220, 126, x + 62, 156)
f.text(20, 228, 'Each new set of arguments is compiled separately into .text. Identical', size=11, fill='mute', mono=False)
f.text(20, 244, 'copies can be folded by the linker; different ones are code bloat.', size=11, fill='mute', mono=False)

# --- top right: vector
X0 = 480
f.text(X0, 60, 'std::vector: three pointers and a buffer', size=13, weight=700, mono=False)
f.rect(X0, 84, 150, 100, fill='p', stroke='p', op=.12, r=8)
f.text(X0 + 12, 104, 'vector<int> v', size=12, weight=700)
for i, lab in enumerate(['begin', 'end', 'cap']):
    f.text(X0 + 12, 128 + i * 22, lab, size=12, fill='mute')
    f.circle(X0 + 140, 124 + i * 22, 3, fill='p', stroke='p')
CX, CY, CW = 680, 94, 26
f.cells(CX, CY, ['1', '2', '3', '4', '5', '', '', ''], w=CW, h=30, col='p', hi=(0, 1, 2, 3, 4))
f.text(CX, CY - 8, 'size 5', size=11, fill='mute', mono=False)
f.text(CX + 8 * CW, CY - 8, 'capacity 8', size=11, fill='mute', anchor='end', mono=False)
f.path(f'M {X0+143} 124 L {CX-14} 124 L {CX-14} 109 L {CX-3} 109', stroke='p', arrow=True)
f.path(f'M {X0+143} 146 L {CX+5*CW} 146 L {CX+5*CW} {CY+33}', stroke='p', arrow=True)
f.path(f'M {X0+143} 168 L {CX+8*CW} 168 L {CX+8*CW} {CY+33}', stroke='p', arrow=True)
f.text(X0, 210, 'Full? Allocate twice the capacity, move_if_noexcept each element', size=11, fill='mute', mono=False)
f.text(X0, 226, 'across, destroy and free the old buffer. Every old iterator and', size=11, fill='mute', mono=False)
f.text(X0, 242, 'pointer into it now dangles. reserve() does the allocation once.', size=11, fill='mute', mono=False)

f.line(20, 266, 900, 266, stroke='line', sw=1)

# --- bottom left: SSO
f.text(20, 296, 'std::string: short text lives inside the object', size=13, weight=700, mono=False)
def strobj(y, label, buf, buf_op):
    f.text(20, y - 8, label, size=12, weight=700)
    f.rect(20, y, 70, 34, fill='c', stroke='c', op=.15, r=4)
    f.text(55, y + 22, 'ptr', size=11, anchor='middle')
    f.rect(90, y, 70, 34, fill='c', stroke='c', op=.15, r=4)
    f.text(125, y + 22, 'size', size=11, anchor='middle')
    f.rect(160, y, 250, 34, fill='c', stroke='c', op=buf_op, r=4)
    f.text(285, y + 22, buf, size=11, anchor='middle', fill='ink' if buf_op > .1 else 'mute')
    f.text(410, y - 8, '32 bytes', size=11, fill='mute', anchor='end', mono=False)
strobj(332, '"hello"', 'h e l l o \\0   (16-byte area)', .25)
f.path('M 55 367 L 55 380 L 172 380 L 172 369', stroke='c', arrow=True)
strobj(418, '"a much longer string of text"', 'capacity (28)', .05)
f.path('M 55 453 L 55 482 L 158 482', stroke='bad', arrow=True)
f.rect(160, 468, 250, 28, fill='bad', stroke='bad', op=.12, r=4)
f.text(285, 486, 'heap: a much longer string…', size=11, anchor='middle')
f.text(20, 522, 'Up to 15 chars: no allocation, ptr points into the object itself.', size=11, fill='mute', mono=False)
f.text(20, 538, 'Longer: one heap block. Moving the string steals the block.', size=11, fill='mute', mono=False)

# --- bottom right: two-phase lookup
f.text(X0, 296, 'Two-phase lookup for a name like describe(x)', size=13, weight=700, mono=False)
f.rect(X0, 310, 420, 54, fill='line', stroke='line', op=.25, r=6)
f.text(X0 + 14, 332, 'template <class T> void show(T x) {', size=11)
f.text(X0 + 14, 350, '    describe(x);     // depends on T', size=11)
boxes = [('k', '1  at the definition', 'Ordinary lookup: sees only the describe overloads', 'declared above the template.'),
         ('ok', '2  at the instantiation', "ADL adds describe overloads from T's own namespace,", 'like shop::describe(Item). Nothing else is added.')]
for i, (col, t, a, b) in enumerate(boxes):
    y = 376 + i * 74
    f.rect(X0, y, 420, 66, fill=col, stroke=col, op=.10, r=8)
    f.text(X0 + 14, y + 20, t, size=12, weight=700)
    f.text(X0 + 14, y + 38, a, size=11, fill='mute', mono=False)
    f.text(X0 + 14, y + 54, b, size=11, fill='mute', mono=False)
f.text(X0, 538, 'So describe(int), declared after show, is never seen by show(5).', size=11, fill='mute', mono=False)
f.save('k10-templates')
