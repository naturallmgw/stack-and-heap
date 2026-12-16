from svg import Fig
f = Fig(920, 470)
f.text(20, 26, 'One command, five programs: what gcc area.c -o area really runs', size=14, weight=700, mono=False)
# files row
xs = [20, 206, 392, 578, 764]
files = [('area.c', '18 lines of C', 'f'), ('area.i', '831 lines of C', 'f'),
         ('area.s', 'assembly text', 'c'), ('area.o', 'object file', 'p'),
         ('area', 'executable', 'k')]
for x, (name, sub, col) in zip(xs, files):
    f.box(x, 50, 136, 58, name, col, size=14, sub=sub)
# tools between files
tools = [('preprocessor', 'cpp (in cc1)', 'gcc -E'), ('compiler', 'cc1', 'gcc -S'),
         ('assembler', 'as', 'gcc -c'), ('linker', 'ld (via collect2)', 'gcc')]
for i, (name, prog, flag) in enumerate(tools):
    x1 = xs[i] + 136; x2 = xs[i + 1]
    f.arrow(x1 + 2, 79, x2 - 2, 79)
    cx = (x1 + x2) / 2
    f.text(cx, 136, name, size=12.5, weight=700, anchor='middle', mono=False)
    f.text(cx, 153, prog, size=11.5, fill='mute', anchor='middle')
    f.text(cx, 170, 'stop here: ' + flag, size=11.5, fill='dim', anchor='middle')
# linker inputs
f.box(520, 200, 170, 48, 'crt1.o, crti.o', 'dim', size=12.5, sub='startup code')
f.box(730, 200, 170, 48, 'libc.so.6', 'dim', size=12.5, sub='printf lives here')
f.arrow(640, 198, 732, 92)
f.arrow(780, 198, 746, 92)
# loading row
f.line(20, 272, 900, 272)
f.text(20, 300, 'At run time: ./area', size=13, weight=700, mono=False)
f.box(20, 316, 200, 58, 'kernel: execve', 'k', size=13, sub='maps the file, reads PT_INTERP')
f.box(260, 316, 200, 58, 'ld-linux-x86-64.so.2', 'k', size=12.5, sub='loads libc, fills the GOT')
f.box(500, 316, 180, 58, '_start', 'k', size=13, sub='from crt1.o')
f.box(720, 316, 180, 58, 'main', 'k', size=13, sub='called by libc')
f.arrow(222, 345, 258, 345); f.arrow(462, 345, 498, 345); f.arrow(682, 345, 718, 345)
f.text(20, 410, 'Each stage only knows its own job. The preprocessor pastes text; the compiler checks and translates one file;', size=12.5, mono=False, fill='mute')
f.text(20, 430, 'the assembler turns text into bytes but leaves holes for names it can\'t place; the linker fills the holes;', size=12.5, mono=False, fill='mute')
f.text(20, 450, 'the loader puts the bytes in memory and connects the remaining names to shared libraries.', size=12.5, mono=False, fill='mute')
f.save('k1-pipeline')
