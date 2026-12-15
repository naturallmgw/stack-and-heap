from svg import Fig
f = Fig(880, 430)
f.text(20, 26, 'Five versions of C, and what each one added', size=14, weight=700, mono=False)
eras = [
    ('C89/C90', '1989', 'f', ['the ANSI standard', 'prototypes, void', 'const, volatile', 'the standard library', 'declarations at the top']),
    ('C99', '1999', 'c', ['// comments, mixed decls', 'designated initializers', 'compound literals', 'VLAs, inline, restrict', 'bool, stdint.h, long long']),
    ('C11', '2011', 'p', ['threads, atomics', '_Generic', '_Static_assert', '_Alignas, _Noreturn', 'anonymous structs']),
    ('C17', '2018', 'k', ['bug fixes only', 'no new features', '', 'the safe default', 'for most compilers']),
    ('C23', '2024', 'ok', ['nullptr, constexpr', 'bool as a keyword', 'typeof, auto', '[[attributes]], #embed', '0b101, 1\'000\'000']),
]
x0, w, gap = 20, 160, 10
f.line(30, 96, 850, 96, stroke='line', sw=2)
for i, (name, year, col, feats) in enumerate(eras):
    x = x0 + i * (w + gap)
    f.circle(x + w / 2, 96, 7, fill=col, stroke=col)
    f.text(x + w / 2, 72, year, size=12, anchor='middle', fill='mute')
    f.box(x, 116, w, 40, name, col, size=14)
    for j, t in enumerate(feats):
        f.text(x + 10, 184 + j * 24, t, size=11.5, fill='mute' if col == 'k' else 'ink')
f.line(20, 316, 860, 316)
f.text(20, 344, 'Compilers pick a version with -std: gcc -std=c89, -std=c99, -std=c11, -std=c17, -std=c23 (c2x in GCC 13).', size=12.5, mono=False)
f.text(20, 368, 'Each version keeps almost all old code working, so a C89 program still compiles today.', size=12.5, mono=False)
f.text(20, 392, 'Upgrading is mostly about clarity and safety: say what you mean, and let the compiler check it.', size=12.5, fill='mute', mono=False)
f.save('c12-versions')
