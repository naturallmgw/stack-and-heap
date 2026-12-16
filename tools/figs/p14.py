from svg import Fig
f = Fig(920, 420)
f.text(20, 26, 'A library someone else can use: a clear layout, tests, and a machine that checks every change', size=14, weight=700, mono=False)
f.rect(20, 46, 400, 190, fill='c', stroke='c', op=.05)
f.text(36, 70, 'project layout', size=13, weight=700, fill='c', mono=False)
rows = [('textstats/', ''), ('  CMakeLists.txt', 'how to build it'), ('  include/textstats/', ''),
        ('    textstats.hpp', 'the public API'), ('  src/textstats.cpp', 'the implementation'),
        ('  tests/test_textstats.cpp', 'unit tests'), ('  README.md', 'how to use it'),
        ('  .github/workflows/ci.yml', 'the CI recipe')]
for i, (a, b) in enumerate(rows):
    y = 94 + i * 18
    f.text(36, y, a, size=12)
    if b: f.text(272, y, b, size=11.5, fill='mute', mono=False)
f.rect(440, 46, 460, 190, fill='ok', stroke='ok', op=.05)
f.text(456, 70, 'continuous integration, on every push', size=13, weight=700, fill='ok', mono=False)
for i, name in enumerate(['push', 'configure', 'build', 'test']):
    x = 456 + i * 110
    f.box(x, 90, 94, 44, name, col='ok', size=12.5)
    if i < 3: f.arrow(x + 96, 112, x + 108, 112, stroke='mute')
f.text(456, 160, 'cmake -B build', size=12); f.text(640, 160, 'cmake --build build', size=12)
f.text(456, 180, 'ctest --test-dir build', size=12)
f.text(456, 206, 'on Linux, macOS and Windows; a red result blocks the merge', size=12, fill='mute', mono=False)
f.line(20, 258, 900, 258)
f.text(20, 284, 'pimpl: the header shows one pointer, the details live in the .cpp file', size=13, weight=700, mono=False)
f.box(20, 300, 280, 70, 'class Report  (header)', col='p', size=12.5, sub='std::unique_ptr<Impl> impl_;')
f.arrow(304, 335, 356, 335, stroke='mute')
f.box(360, 300, 280, 70, 'struct Report::Impl  (.cpp)', col='p', size=12.5, sub='maps, buffers, caches...')
f.lines(660, 318, ['change Impl freely:', 'only one file recompiles,', 'and sizeof(Report) stays 8'], size=12, mono=False)
f.text(20, 400, 'Users depend on the header. Everything you can keep out of it, you can change without breaking them.', size=12.5, fill='mute', mono=False)
f.save('p14-library')
