from svg import Fig
f = Fig(920, 400)
f.text(20, 26, 'A view pipeline is lazy: each element is pulled through every stage only when it is asked for', size=14, weight=700, mono=False)
f.text(20, 56, 'auto top = scores | views::filter(passed) | views::transform(grade) | views::take(3);', size=12.5)
f.text(20, 88, 'scores', size=12, fill='mute', mono=False)
f.cells(80, 72, ['72', '38', '91', '55', '20', '64', '88'], w=54, h=30, col='c', size=12, hi=(0, 1, 2, 3, 4, 5))
f.text(80 + 6*54 + 27, 124, 'never read', size=11.5, fill='mute', anchor='middle', mono=False)
f.box(20, 150, 220, 56, 'views::filter', col='k', size=13, sub='keep score >= 40')
f.arrow(244, 178, 286, 178, stroke='mute')
f.box(290, 150, 220, 56, 'views::transform', col='k', size=13, sub='score -> letter grade')
f.arrow(514, 178, 556, 178, stroke='mute')
f.box(560, 150, 180, 56, 'views::take(3)', col='k', size=13, sub='stop after three')
f.arrow(744, 178, 778, 178, stroke='mute')
f.cells(782, 163, ['B', 'A', 'C'], w=40, h=30, col='p', size=13)
f.text(20, 236, '38 and 20 fail the filter. 88 is never read: once take(3) has three grades, nothing asks for more.', size=12.5, mono=False)
f.text(20, 256, 'No temporary vectors are built between the stages; a view only holds a reference to scores and the lambdas.', size=12.5, fill='mute', mono=False)
f.line(20, 278, 900, 278)
cols = [(20, 'C++17', 'c', ['structured bindings, if with initialiser', 'string_view, optional, variant', 'std::filesystem, parallel algorithms']),
        (320, 'C++20', 'p', ['ranges and views, std::span', 'concepts, coroutines, modules', 'std::format, three-way comparison <=>']),
        (620, 'C++23', 'k', ['std::expected, std::print', 'deducing this, std::generator', 'views::zip, enumerate, chunk, slide'])]
for x, name, col, rows in cols:
    f.text(x, 306, name, size=14, weight=700, fill=col)
    f.lines(x, 330, rows, size=12, mono=False)
f.save('p12-modern')
