from svg import Fig
f = Fig(920, 600)
f.text(20, 26, 'Lifetimes and exceptions underneath: what runs around main, and what a throw does', size=14, weight=700, mono=False)

# --- top: a program's life
f.text(20, 60, "A program's life: code that runs before and after main", size=13, weight=700, mono=False)
steps = [('_start', 'libc sets up', 'f'), ('globals zeroed', '.bss, by the loader', 'line'),
         ('dynamic init', '.init_array, in order', 'c'), ('main()', 'your program', 'p'),
         ('exit()', 'dtors + atexit, reversed', 'c'), ('_exit', 'back to the kernel', 'f')]
W, G, Y = 130, 20, 76
for i, (a, b, col) in enumerate(steps):
    x = 20 + i * (W + G)
    f.box(x, Y, W, 56, a, col=col if col != 'line' else 'mute', size=13, sub=b)
    if i: f.arrow(x - G + 2, Y + 28, x - 3, Y + 28)
f.text(20, Y + 80, 'Constant-initialised globals need no code: their values are already in the file. Everything else runs from .init_array,', size=11, fill='mute', mono=False)
f.text(20, Y + 96, 'one file after another, and registers its destructor so exit() can run it later, newest first.', size=11, fill='mute', mono=False)

# --- bottom: a throw
TY = 216
f.line(20, TY - 18, 900, TY - 18, stroke='line', sw=1)
f.text(20, TY + 8, 'One throw, two passes up the stack', size=13, weight=700, mono=False)
frames = [('place()', 'try { ... } catch (TaxError&)', 'ok'),
          ('load_order()', 'string note: has a destructor', 'c'),
          ('validate()', 'Frame f: has a destructor', 'c'),
          ('price_item()', 'Frame f: has a destructor', 'c'),
          ('lookup_tax()', 'throw TaxError(region);', 'bad')]
SX, SW, SY, FH = 40, 270, TY + 40, 52
f.text(SX, SY - 8, 'the stack (callers above)', size=11, fill='mute', mono=False)
for i, (a, b, col) in enumerate(frames):
    y = SY + i * FH
    f.rect(SX, y, SW, FH - 6, fill=col, stroke=col, op=.12, r=6)
    f.text(SX + 12, y + 19, a, size=12, weight=700)
    f.text(SX + 12, y + 36, b, size=11, fill='mute')
top, bot = SY + 22, SY + 4 * FH + 22
f.path(f'M {SX+SW+18} {bot} L {SX+SW+18} {top}', stroke='k', sw=2, dash='5 4', arrow=True)
f.path(f'M {SX+SW+48} {bot} L {SX+SW+48} {top}', stroke='p', sw=2, arrow=True)
f.text(SX + SW + 18, bot + 26, '1', size=13, weight=700, anchor='middle', fill='k')
f.text(SX + SW + 48, bot + 26, '2', size=13, weight=700, anchor='middle', fill='p')
for i in (1, 2, 3):
    f.circle(SX + SW + 48, SY + i * FH + 20, 4, fill='p', stroke='p')

RX, RW = 400, 500
notes = [
    ('k', 'throw', ['__cxa_allocate_exception puts the TaxError in its own heap', 'block; __cxa_throw hands it to the unwinder.']),
    ('k', '1  search (nothing runs yet)', ['Walk up frame by frame using .eh_frame. In each, the personality', 'routine reads .gcc_except_table: is there a matching catch here?']),
    ('p', '2  cleanup', ['Walk up again. In each frame, jump to its landing pad, run the', 'destructors (dots), then _Unwind_Resume carries on upwards.']),
    ('ok', 'catch', ['Land in the handler. __cxa_begin_catch / __cxa_end_catch bracket', "it, and the end of the handler frees the exception's block."]),
]
NH = 72
for i, (col, title, lines) in enumerate(notes):
    y = SY - 16 + i * (NH + 8)
    f.rect(RX, y, RW, NH, fill=col, stroke=col, op=.10, r=8)
    f.text(RX + 14, y + 22, title, size=12, weight=700)
    for j, l in enumerate(lines):
        f.text(RX + 14, y + 42 + j * 16, l, size=11, fill='mute', mono=False)
f.save('k9-lifetimes')
