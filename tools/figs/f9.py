from svg import Fig
f = Fig(880, 320)
f.text(20, 26, 'Catch each bug as early as possible', size=14, weight=700, mono=False)
f.arrow(20, 60, 860, 60, stroke='mute', sw=2)
for x, t in [(20, 'write'), (250, 'compile'), (520, 'run'), (760, 'investigate')]:
    f.circle(x + 8, 60, 6, fill='mute', stroke='none'); f.text(x + 18, 50, t, size=12, fill='mute')
cols = [(20, 'Read the error', 'f', ['first error first', 'file:line:column', 'the note lines', 'fix one, rebuild']),
        (240, 'Warnings', 'c', ['-Wall -Wextra', '-Werror in CI', '-Wshadow -Wconversion', 'catches = for ==,', 'bad formats, missing return']),
        (460, 'Sanitizers', 'p', ['-fsanitize=address', '  overflows, use after free', '-fsanitize=undefined', '  overflow, bad shifts', 'Valgrind: no rebuild needed']),
        (680, 'Debugger', 'k', ['gdb / lldb', 'break, run, next, step', 'print, bt, frame', 'watch a variable', 'compile with -g -O0'])]
for x, title, col, lines in cols:
    f.rect(x, 84, 190, 190, fill=col, stroke=col, op=.1)
    f.text(x + 14, 110, title, size=14, weight=700, mono=False)
    f.lines(x + 14, 138, lines, size=12, gap=24)
f.text(20, 304, 'cheaper and earlier on the left; more precise on the right', size=12, fill='mute')
f.save('f9-tools')
