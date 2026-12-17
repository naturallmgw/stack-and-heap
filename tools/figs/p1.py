from svg import Fig
f = Fig(920, 440)
f.text(20, 26, 'From C to C++: the same machine, safer ways to say things', size=14, weight=700, mono=False)

f.text(20, 60, 'In C', size=12, weight=700, fill='c', mono=False)
f.text(250, 60, 'In C++', size=12, weight=700, fill='p', mono=False)
rows = [
    ('printf("%d", n);', 'std::cout << n;', 'no format string to get wrong'),
    ('char buf[64]; strcat(buf, s);', 'std::string t; t += s;', 'grows by itself, knows its length'),
    ('void f(int *out);', 'void f(int& out);', 'can\'t be null, no & at the call'),
    ('NULL  or  0', 'nullptr', 'a pointer, never an int'),
    ('print_int, print_double', 'print(int), print(double)', 'one name, picked by type'),
    ('lib_init, lib_free', 'lib::init, lib::free', 'namespaces keep names apart'),
]
for i, (c, p, why) in enumerate(rows):
    y = 72 + i * 52
    f.box(20, y, 214, 30, c, col='c', size=10, weight=400)
    f.arrow(236, y + 15, 248, y + 15)
    f.box(250, y, 214, 30, p, col='p', size=10, weight=400)
    f.text(250, y + 44, why, size=10, fill='mute', mono=False)

X = 510
f.line(490, 50, 490, 400, stroke='line', sw=1)
f.text(X, 60, 'A reference and a pointer to the same int', size=12, weight=700, mono=False)
f.text(X, 84, 'int score = 25;   int& r = score;   int* p = &score;', size=10, fill='k')

# the int
f.box(X + 150, 118, 120, 46, '25', col='ok', size=16, sub='0x7ffd...a4')
f.text(X + 210, 112, 'score', size=11, anchor='middle', weight=700)
# r: a second label on the same box
f.box(X + 20, 124, 70, 34, 'r', col='p', size=13)
f.line(X + 92, 141, X + 148, 141, stroke='p', sw=1.5, dash='4 3')
f.text(X + 20, 176, 'r: another name for score.', size=10, fill='mute', mono=False)
f.text(X + 20, 190, 'Fixed for life, never null.', size=10, fill='mute', mono=False)
# p: a separate variable holding the address
f.box(X + 150, 230, 120, 46, '0x7ffd...a4', col='k', size=11, sub='p, 8 bytes')
f.arrow(X + 210, 228, X + 210, 166)
f.text(X + 20, 240, 'p: its own variable,', size=10, fill='mute', mono=False)
f.text(X + 20, 254, 'holding an address.', size=10, fill='mute', mono=False)
f.text(X + 20, 268, 'Can be re-pointed', size=10, fill='mute', mono=False)
f.text(X + 20, 282, 'or set to nullptr.', size=10, fill='mute', mono=False)

f.box(X, 306, 390, 30, 'r = bonus;   copies bonus INTO score', col='bad', size=10, weight=400)
f.box(X, 344, 390, 30, 'p = &bonus;  p now points somewhere else', col='line', size=10, weight=400)
f.text(X, 394, 'Under the hood a compiler usually stores a reference', size=10, fill='mute', mono=False)
f.text(X, 408, 'as a hidden pointer; the difference is in the rules.', size=10, fill='mute', mono=False)

f.save('p1-c-to-cpp')
