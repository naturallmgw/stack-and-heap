from svg import Fig
f = Fig(920, 400)
f.text(20, 26, 'Work moved from run time to compile time: the program ships with the answers already in it', size=14, weight=700, mono=False)
f.rect(20, 46, 420, 230, fill='k', stroke='k', op=.06)
f.text(36, 72, 'compile time (g++ runs this)', size=13, weight=700, fill='k', mono=False)
f.lines(36, 100, ['constexpr auto table = make_crc_table();',
                  '  for n in 0..255:',
                  '    c = n; 8 times: shift, maybe xor',
                  '    table[n] = c',
                  'static_assert(crc32("123456789")',
                  '              == 0xCBF43926);'], size=12.5)
f.text(36, 262, 'a wrong table stops the build', size=12, fill='mute', mono=False)
f.arrow(444, 160, 496, 160, stroke='k')
f.rect(500, 46, 400, 230, fill='c', stroke='c', op=.06)
f.text(516, 72, 'the executable (.rodata)', size=13, weight=700, fill='c', mono=False)
f.cells(516, 92, ['00000000', '77073096', 'ee0e612c', '990951ba'], w=92, h=28, col='c', size=11)
f.cells(516, 124, ['076dc419', '706af48f', 'e963a535', '9e6495a3'], w=92, h=28, col='c', size=11)
f.text(516, 172, '... 256 constants, 1 KB, written in by the compiler', size=12, fill='mute', mono=False)
f.text(516, 210, 'run time: crc = table[(crc ^ byte) & 0xff] ^ (crc >> 8)', size=11.5)
f.text(516, 232, 'one load per byte, no setup code at start-up', size=12, fill='mute', mono=False)
f.line(20, 300, 900, 300)
f.text(20, 330, 'constexpr', size=13, weight=700, fill='p'); f.text(130, 330, 'may run at compile time, and must if the result is needed as a constant', size=12.5, mono=False)
f.text(20, 354, 'consteval', size=13, weight=700, fill='p'); f.text(130, 354, 'must run at compile time, every call', size=12.5, mono=False)
f.text(20, 378, 'constinit', size=13, weight=700, fill='p'); f.text(130, 378, 'a global that must be initialised at compile time, but can change later', size=12.5, mono=False)
f.save('p11-compile-time')
