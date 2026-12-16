from svg import Fig
f = Fig(880, 450)
f.text(20, 26, 'A virtual call looks up the function in the object\'s own table at run time', size=14, weight=700, mono=False)
# hierarchy
f.box(130, 52, 160, 36, 'Shape', 'p', size=13, sub='virtual area()')
f.box(30, 140, 150, 36, 'Circle', 'c', size=13, sub='area() override')
f.box(240, 140, 150, 36, 'Rect', 'c', size=13, sub='area() override')
f.arrow(105, 138, 180, 92, stroke='mute'); f.arrow(315, 138, 240, 92, stroke='mute')
f.text(30, 210, 'a Circle is a Shape: a Shape& or Shape*', size=12, fill='mute', mono=False)
f.text(30, 228, 'can refer to either kind of object', size=12, fill='mute', mono=False)
# objects and vtables
f.text(450, 60, 'objects in memory', size=12.5, weight=700, mono=False)
f.cells(450, 72, ['vptr', 'r = 2'], w=70, h=32, col='c', size=12)
f.text(610, 93, 'a Circle', size=12, fill='mute', mono=False)
f.cells(450, 128, ['vptr', 'w = 3', 'h = 4'], w=70, h=32, col='c', size=12)
f.text(670, 149, 'a Rect', size=12, fill='mute', mono=False)
f.text(450, 202, 'one vtable per class, shared by its objects', size=12.5, weight=700, mono=False)
f.box(450, 214, 190, 32, 'Circle::area', 'k', size=12)
f.box(660, 214, 190, 32, 'Rect::area', 'k', size=12)
f.path('M 485 104 C 470 160, 500 190, 520 212', stroke='c', arrow=True)
f.path('M 485 160 C 600 175, 700 190, 740 212', stroke='c', arrow=True)
f.line(20, 270, 860, 270)
f.text(20, 298, 'What  s.area()  compiles to, when s is a Shape&:', size=13, weight=700, mono=False)
steps = [('load the vptr', 'from the object'), ('load slot 0', 'from the vtable'), ('call through', 'the pointer')]
for i, (a, b) in enumerate(steps):
    x = 20 + i * 220
    f.box(x, 314, 196, 46, a, 'p', size=12.5, sub=b)
    if i < 2: f.arrow(x + 196, 337, x + 218, 337)
f.text(690, 334, 'two loads and an', size=12, fill='mute', mono=False); f.text(690, 352, 'indirect call', size=12, fill='mute', mono=False)
f.text(20, 398, 'A non-virtual call is fixed at compile time by the static type. A virtual call follows the object\'s real', size=12.5, mono=False)
f.text(20, 420, 'type, which is what lets one loop over Shape& handle circles, rectangles and shapes written next year.', size=12.5, mono=False)
f.save('p5-vtable')
