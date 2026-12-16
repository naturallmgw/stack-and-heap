from svg import Fig
f = Fig(920, 580)
f.text(20, 26, 'The C++ object model: a Widget in memory, its two vptrs, and the vtables they point to', size=14, weight=700, mono=False)
f.text(20, 52, 'struct Widget : Drawable, Clickable { char hotkey; int id; double opacity; };  both bases have virtual functions', size=11, fill='mute')

# --- left: the object, 8 bytes per row
f.text(20, 82, 'One Widget object, 40 bytes (8 per row)', size=13, weight=700, mono=False)
X, B, Y0, RH = 64, 40, 94, 40      # left edge, px per byte, top, row height
def cell(row, b0, nb, label, col, pad=False):
    x, y = X + b0 * B, Y0 + row * RH
    if pad:
        f.rect(x + 2, y + 4, nb * B - 4, RH - 8, fill='none', stroke='dim', op=1, r=4, dash='4 3')
        f.text(x + nb * B / 2, y + RH / 2 + 4, 'pad' if nb > 1 else '', size=11, anchor='middle', fill='dim')
    else:
        f.rect(x + 2, y + 4, nb * B - 4, RH - 8, fill=col, stroke=col, op=.16, r=4)
        f.text(x + nb * B / 2, y + RH / 2 + 4, label, size=12, anchor='middle', weight=700)
for r in range(5):
    f.text(X - 10, Y0 + r * RH + RH / 2 + 4, str(r * 8), size=11, anchor='end', fill='mute')
cell(0, 0, 8, 'vptr', 'k')
cell(1, 0, 2, 'layer', 'k'); cell(1, 2, 6, '', None, pad=True)
cell(2, 0, 8, 'vptr', 'c')
cell(3, 0, 1, 'bool', 'c'); cell(3, 1, 1, 'char', 'p'); cell(3, 2, 2, '', None, pad=True); cell(3, 4, 4, 'id', 'p')
cell(4, 0, 8, 'opacity', 'p')
ly = Y0 + 5 * RH + 22
for i, (lab, col) in enumerate([('Drawable part', 'k'), ('Clickable part', 'c'), ("Widget's own", 'p')]):
    x = X + i * 112
    f.rect(x, ly - 10, 12, 12, fill=col, stroke=col, op=.3, r=2)
    f.text(x + 18, ly, lab, size=11, fill='mute', mono=False)
f.text(X, ly + 20, 'bool = enabled, char = hotkey: Widget reuses the', size=11, fill='mute', mono=False)
f.text(X, ly + 36, "padding at the end of the Clickable part", size=11, fill='mute', mono=False)

# --- right: the two vtables
VX, VW, ER = 480, 250, 24
def vtable(y, title, rows, col, first_fn):
    f.text(VX, y - 8, title, size=12, weight=700, mono=False)
    for i, (a, b) in enumerate(rows):
        fn = i >= first_fn
        f.rect(VX, y + i * ER, VW, ER, fill=col if fn else 'none', stroke=col, op=.10, r=0, sw=1)
        f.text(VX + 8, y + i * ER + 16, a, size=11, fill='ink' if fn else 'mute')
        if b: f.text(VX + VW - 8, y + i * ER + 16, b, size=11, anchor='end', fill='mute')
    return y + first_fn * ER
ya = vtable(100, 'vtable for Widget (used by the Drawable part)', [
    ('offset-to-top', '0'), ('typeinfo', 'Widget'), ('~Widget()', 'slot 0'), ('~Widget() + delete', 'slot 1'),
    ('Widget::draw', 'slot 2'), ('Widget::click', 'slot 3')], 'k', 2)
yb = vtable(290, 'vtable for the Clickable part of Widget', [
    ('offset-to-top', '-16'), ('typeinfo', 'Widget'), ('thunk to ~Widget()', 'slot 0'),
    ('thunk to ~Widget() + delete', 'slot 1'), ('thunk to Widget::click', 'slot 2')], 'c', 2)
f.path(f'M {X + 8*B - 2} {Y0 + RH/2} C 430 {Y0 + RH/2}, 430 {ya + 12}, {VX - 2} {ya + 12}', stroke='k', sw=1.6, arrow=True)
f.path(f'M {X + 8*B - 2} {Y0 + 2*RH + RH/2} C 430 {Y0 + 2*RH + RH/2}, 430 {yb + 12}, {VX - 2} {yb + 12}', stroke='c', sw=1.6, arrow=True)
f.text(VX + VW + 12, 166, 'a vptr points at the', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 181, 'first function; the two', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 196, 'entries above it feed', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 211, 'dynamic_cast and typeid', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 360, 'a thunk subtracts 16', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 375, 'from this, then jumps', size=11, fill='mute', mono=False)
f.text(VX + VW + 12, 390, 'to the real function', size=11, fill='mute', mono=False)

# --- bottom: a virtual call through Clickable*
f.text(20, 450, 'What c->click() compiles to, with c a Clickable* that points 16 bytes into a Widget', size=13, weight=700, mono=False)
steps = [('mov rax, [rdi]', 'load the vptr at c', 'c'), ('call [rax + 16]', 'slot 2 of that vtable', 'c'),
         ('sub rdi, 16', 'the thunk fixes this', 'f'), ('jmp Widget::click', 'this is the Widget now', 'p')]
x = 20
for i, (a, b, col) in enumerate(steps):
    f.box(x, 468, 200, 70, a, col=col, size=13, sub=b)
    if i < 3: f.arrow(x + 202, 503, x + 226, 503)
    x += 228
f.save('k8-object-model')
