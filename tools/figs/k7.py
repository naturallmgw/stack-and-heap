from svg import Fig
f = Fig(920, 560)
f.text(20, 26, 'Reading x86-64: registers, one instruction taken apart, and how compares drive jumps', size=14, weight=700, mono=False)

# --- row 1 left: one register, four names
f.text(20, 60, 'One register, four names', size=13, weight=700, mono=False)
X0, W = 20, 440
rows = [('rax', 64, 'k'), ('eax', 32, 'c'), ('ax', 16, 'p'), ('al', 8, 'f')]
y = 74
for name, bits, col in rows:
    w = W * bits / 64
    f.rect(X0 + W - w, y, w, 26, fill=col, stroke=col, op=.16, r=4)
    f.text(X0 + W - w + 8, y + 18, name, size=12, weight=700)
    if w < 120:
        f.text(X0 + W - w - 8, y + 18, f'{bits} bits', size=11, anchor='end', fill='mute')
    else:
        f.text(X0 + W - 8, y + 18, f'{bits} bits', size=11, anchor='end', fill='mute')
    y += 32
f.text(20, 220, 'Writing eax clears the top 32 bits of rax.', size=11, fill='mute')
f.text(20, 236, 'Writing ax or al leaves the rest alone.', size=11, fill='mute')

# --- row 1 right: roles under System V
f.text(490, 60, 'Who uses which register (System V, Linux and macOS)', size=13, weight=700, mono=False)
roles = [('arguments', 'rdi rsi rdx rcx r8 r9', 'k'),
         ('float arguments', 'xmm0 to xmm7', 'k'),
         ('return value', 'rax  (xmm0 for a double)', 'ok'),
         ('callee-saved', 'rbx rbp r12 r13 r14 r15', 'p'),
         ('stack pointer', 'rsp, 16-aligned at a call', 'bad')]
y = 74
for label, regs, col in roles:
    f.rect(490, y, 410, 26, fill=col, stroke=col, op=.10, r=4)
    f.text(500, y + 18, label, size=11, fill='mute', mono=False)
    f.text(640, y + 18, regs, size=12, weight=700)
    y += 32

# --- row 2: anatomy of one instruction
f.text(20, 280, 'One instruction, taken apart (Intel syntax: destination first)', size=13, weight=700, mono=False)
parts = [('mov', 'k', 'what to do'), ('eax,', 'ok', 'destination'), ('DWORD PTR', 'f', '4 bytes'),
         ('[rdi', 'c', 'base'), ('+ rcx*4', 'p', 'index * scale'), ('+ 8]', 'bad', 'displacement')]
x = 20
widths = [90, 90, 150, 90, 150, 110]
for (t, col, lab), w in zip(parts, widths):
    f.rect(x, 296, w - 8, 40, fill=col, stroke=col, op=.14, r=5)
    f.text(x + (w - 8) / 2, 322, t, size=14, weight=700, anchor='middle')
    f.text(x + (w - 8) / 2, 356, lab, size=11, anchor='middle', fill='mute', mono=False)
    x += w
f.text(20, 386, 'reads the 4 bytes at address rdi + rcx*4 + 8 into eax: for an int array a in rdi, that is a[i + 2] with i in rcx', size=11, fill='mute')

# --- row 3: flags and jumps
f.text(20, 428, 'Compares set flags; jumps, cmov and set read them', size=13, weight=700, mono=False)
f.box(20, 446, 236, 80, 'cmp rax, rdx', col='k', size=13, sub='computes rax - rdx, keeps flags')
f.arrow(258, 486, 282, 486)
f.box(284, 446, 150, 80, 'flags', col='f', size=13, sub='ZF  SF  CF  OF')
f.arrow(436, 486, 458, 486)
f.rect(460, 446, 440, 80, fill='p', stroke='p', op=.10, r=6)
f.text(476, 470, 'signed:    jl  jle  jg  jge   cmovl  setg', size=12)
f.text(476, 492, 'unsigned:  jb  jbe  ja  jae   cmovb  seta', size=12)
f.text(476, 514, 'equality:  je  jne            cmove  sete', size=12)
f.save('k7-asm')
