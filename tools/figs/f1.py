from svg import Fig
f = Fig(920, 470)
f.text(20, 26, 'One gcc command, four tools, then the operating system', size=14, weight=700, mono=False)

steps = [('hello.c', 'your source', 'line'), ('hello.i', 'preprocessed', 'c'), ('hello.s', 'assembly', 'c'),
         ('hello.o', 'machine code', 'k'), ('hello', 'executable', 'p')]
tools = ['preprocessor', 'compiler', 'assembler', 'linker']
flags = ['gcc -E', 'gcc -S', 'gcc -c', 'gcc']
x = 20
for i, (name, sub, col) in enumerate(steps):
    f.box(x, 60, 130, 52, name, col=col, size=12, sub=sub)
    if i < len(tools):
        f.arrow(x + 132, 86, x + 176, 86)
        f.text(x + 154, 52, tools[i], size=10, fill='mute', anchor='middle', mono=False)
        f.text(x + 154, 128, flags[i], size=10, fill='k', anchor='middle')
    x += 178
f.text(20, 160, 'Each tool stops at its own file if you ask it to: gcc -E prints hello.i, gcc -S writes hello.s, gcc -c writes hello.o.', size=11, fill='mute', mono=False)
f.text(20, 178, 'Plain gcc runs all four and deletes the files in between.', size=11, fill='mute', mono=False)

f.line(20, 198, 900, 198, stroke='line', sw=1)

# bottom left: what each step adds
f.text(20, 228, 'What each step adds', size=13, weight=700, mono=False)
rows = [('preprocessor', 'pastes in stdio.h, removes comments: ~800 lines'),
        ('compiler', 'checks the C, translates it into assembly text'),
        ('assembler', 'turns assembly into machine code bytes'),
        ('linker', 'joins your code with printf from the C library')]
for i, (t, d) in enumerate(rows):
    y = 248 + i * 34
    f.box(20, y, 120, 26, t, col='line', size=10)
    f.text(152, y + 17, d, size=11, mono=False)

# bottom right: running it
X0 = 520
f.text(X0, 228, 'Running it', size=13, weight=700, mono=False)
f.box(X0, 248, 110, 34, '$ ./hello', col='line', size=11)
f.arrow(X0 + 112, 265, X0 + 150, 265)
f.box(X0 + 152, 248, 110, 34, 'loader', col='p', size=11, sub=None)
f.arrow(X0 + 264, 265, X0 + 300, 265)
f.box(X0 + 302, 248, 80, 34, 'main()', col='k', size=11)
f.text(X0, 312, 'The operating system copies the program into memory,', size=11, mono=False)
f.text(X0, 328, 'links in the C library and calls main.', size=11, mono=False)
f.box(X0, 346, 382, 34, 'return 0;   ->   exit status 0   ->   echo $? prints 0', col='ok', size=11, weight=400)
f.text(X0, 402, '0 means success. Any other value, up to 255, means', size=11, fill='mute', mono=False)
f.text(X0, 418, 'something went wrong; scripts and make check it.', size=11, fill='mute', mono=False)
f.text(20, 400, 'Errors stop the build at the step that found them.', size=11, fill='mute', mono=False)
f.text(20, 416, 'Warnings let it finish, so read them anyway.', size=11, fill='mute', mono=False)

f.save('f1-build')
