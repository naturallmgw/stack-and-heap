from svg import Fig
f = Fig(920, 580)
f.text(20, 26, 'Inside the toolchain: front end, IR, back end, debug info and builds', size=14, weight=700, mono=False)

# --- top: the compiler pipeline
f.text(20, 60, 'One compiler, three halves', size=13, weight=700, mono=False)
stages = [('source', 'line', 84), ('tokens', 'c', 84), ('AST', 'c', 70), ('IR', 'k', 70),
          ('optimised IR', 'k', 120), ('instructions', 'p', 110), ('assembly', 'p', 96)]
x = 20
for i, (lab, col, w) in enumerate(stages):
    f.box(x, 74, w, 34, lab, col=col, size=11)
    if i < len(stages) - 1: f.arrow(x + w + 2, 91, x + w + 16, 91)
    x += w + 18
f.text(20 + (84 + 84 + 70 + 36 + 36) / 2 + 20, 128, 'front end: lex, parse, check types', size=11, fill='c', anchor='middle', mono=False)
f.text(400, 128, 'middle: passes on IR', size=11, fill='k', anchor='middle', mono=False)
f.text(700, 128, 'back end: select, allocate registers, emit', size=11, fill='p', anchor='middle', mono=False)
f.text(20, 154, 'GCC: GENERIC, then GIMPLE (middle), then RTL (back end).   Clang: AST, then LLVM IR, then MachineInstr.', size=11, fill='mute', mono=False)
f.text(20, 172, 'One IR in the middle lets many languages share one optimiser and many CPUs share one front end.', size=11, fill='mute', mono=False)

f.line(20, 190, 900, 190, stroke='line', sw=1)

# --- bottom left: DWARF
f.text(20, 220, 'Debug info: from addresses back to lines', size=13, weight=700, mono=False)
f.text(20, 242, '.text (machine code)', size=11, fill='mute', mono=False)
f.text(250, 242, '.debug_line table', size=11, fill='mute', mono=False)
rows = [('0x1139', 'calc.c:4'), ('0x1141', 'calc.c:5'), ('0x114a', 'calc.c:7')]
for i, (a, l) in enumerate(rows):
    y = 254 + i * 38
    f.box(20, y, 160, 30, a, col='line', size=11)
    f.box(250, y, 150, 30, l, col='k', size=11)
    f.arrow(182, y + 15, 246, y + 15)
f.text(20, 386, '-g adds .debug_info (types, variables, scopes) and', size=11, mono=False)
f.text(20, 402, '.debug_line (address to file and line). The code is the', size=11, mono=False)
f.text(20, 418, 'same with or without -g; only extra sections are added.', size=11, mono=False)
f.text(20, 442, 'gdb, addr2line, perf and sanitizers all read these tables.', size=11, fill='mute', mono=False)
f.text(20, 458, 'strip removes them; -gsplit-dwarf keeps them in .dwo files.', size=11, fill='mute', mono=False)

# --- bottom right: build graph and cache
X0 = 470
f.text(X0, 220, 'Builds: rebuild only what changed', size=13, weight=700, mono=False)
f.box(X0 + 150, 240, 100, 30, 'calc', col='p', size=11)
objs = [('lexer.o', 'line'), ('parser.o', 'bad'), ('codegen.o', 'bad')]
for i, (o, col) in enumerate(objs):
    ox = X0 + i * 140
    f.box(ox, 300, 110, 30, o, col=col, size=11)
    f.arrow(ox + 55, 298, X0 + 200, 272)
f.box(X0 + 140, 360, 110, 30, 'ast.h  (edited)', col='bad', size=11)
f.arrow(X0 + 180, 358, X0 + 195, 332)
f.arrow(X0 + 230, 358, X0 + 335, 332)
f.text(X0, 414, 'make compares timestamps along these arrows: edit ast.h and', size=11, mono=False)
f.text(X0, 430, 'only parser.o, codegen.o and calc are rebuilt. -MMD writes', size=11, mono=False)
f.text(X0, 446, 'the header edges for you; Ninja runs independent steps at once.', size=11, mono=False)
f.box(X0, 470, 420, 44, 'ccache: hash(preprocessed source + flags + compiler)', col='ok', size=11, weight=400, sub='seen this hash before? copy the old .o instead of compiling')

f.save('k13-toolchain')
