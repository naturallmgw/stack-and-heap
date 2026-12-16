from svg import Fig
f = Fig(880, 430)
f.text(20, 26, 'A template is a pattern: the compiler writes a separate function for each type you use it with', size=14, weight=700, mono=False)
f.rect(20, 48, 330, 120, fill='p', stroke='p', op=.06, r=10)
f.text(36, 76, 'template <typename T>', size=13, weight=700, fill='p')
f.text(36, 100, 'T largest(T a, T b) {', size=13)
f.text(52, 124, 'return a < b ? b : a;', size=13)
f.text(36, 148, '}', size=13)
calls = [('largest(3, 9)', 'T = int', 'int largest(int, int)'),
         ('largest(2.5, 1.0)', 'T = double', 'double largest(double, double)'),
         ('largest(s1, s2)', 'T = std::string', 'string largest(string, string)')]
for i, (c, t, g) in enumerate(calls):
    y = 52 + i * 44
    f.box(400, y, 160, 32, c, 'c', size=12)
    f.text(570, y + 21, t, size=11.5, fill='mute')
    f.box(660, y, 200, 32, g, 'k', size=11)
    f.arrow(352, 108, 398, y + 16, stroke='mute')
f.text(400, 200, 'deduction: T is worked out from the arguments', size=12, fill='mute', mono=False)
f.line(20, 226, 860, 226)
f.text(20, 254, 'Templates can take values too, so sizes are checked by the compiler', size=13, weight=700, mono=False)
f.box(20, 270, 280, 36, 'RingBuffer<double, 8>', 'c', size=12.5)
f.cells(320, 272, ['', '', '', '', '', '', '', ''], w=34, h=32, col='k')
f.text(600, 293, '8 slots, size fixed at compile time', size=12, fill='mute', mono=False)
f.box(20, 316, 280, 36, 'RingBuffer<Reading, 4>', 'c', size=12.5)
f.cells(320, 318, ['', '', '', ''], w=68, h=32, col='k')
f.text(600, 339, 'a different type, its own code', size=12, fill='mute', mono=False)
f.text(20, 386, 'There is no run-time cost: each instantiation is ordinary code for one type, as if you had written it', size=12.5, mono=False)
f.text(20, 406, 'by hand. The price is paid at compile time, and in code size when many types are used.', size=12.5, mono=False)
f.save('p6-templates')
