from svg import Fig
f = Fig(880, 430)
f.text(20, 26, 'An operator is a function with a special name: the compiler rewrites the expression into a call', size=14, weight=700, mono=False)
rows = [('a + b', 'operator+(a, b)', 'free function: both sides convert alike', 'c'),
        ('a += b', 'a.operator+=(b)', 'member: changes a, returns *this', 'c'),
        ('a == b', 'operator==(a, b)', 'a != b is rewritten as !(a == b)', 'p'),
        ('a < b', '(a <=> b) < 0', 'one <=> gives you <, <=, > and >=', 'p'),
        ('cout << a', 'operator<<(cout, a)', 'free (often a friend): the stream is on the left', 'k'),
        ('m(1, 2)', 'm.operator()(1, 2)', 'call operator: objects used like functions', 'k'),
        ('if (x)', 'x.operator bool()', 'make conversions explicit to avoid surprises', 'bad')]
f.text(20, 58, 'you write', size=12, fill='mute', mono=False); f.text(190, 58, 'the compiler calls', size=12, fill='mute', mono=False); f.text(460, 58, 'how to write it', size=12, fill='mute', mono=False)
for i, (a, b, c, col) in enumerate(rows):
    y = 70 + i * 40
    f.box(20, y, 140, 30, a, col, size=12.5)
    f.arrow(162, y + 15, 186, y + 15)
    f.rect(190, y, 250, 30, fill=col, stroke=col, op=.06, r=6); f.text(202, y + 20, b, size=12.5)
    f.text(460, y + 20, c, size=12.5, mono=False)
f.line(20, 362, 860, 362)
f.text(20, 390, 'Overload an operator only when it means what it means for built-in types: + adds, == compares, << prints.', size=12.5, mono=False)
f.text(20, 412, 'A Fraction, a Vector or a Money type then reads like int, and generic code that uses + or < works on it too.', size=12.5, mono=False)
f.save('p4-operators')
