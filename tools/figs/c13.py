from svg import Fig
f = Fig(880, 480)
f.text(20, 26, 'A microcontroller\'s memory map: flash, RAM and peripheral registers share one address space', size=14, weight=700, mono=False)
def region(x, y, w, h, label, addr, col, rows):
    f.rect(x, y, w, h, fill=col, stroke=col, op=.08, r=8)
    f.text(x + 12, y + 22, label, size=13, weight=700)
    f.text(x + w - 10, y + 22, addr, size=11, anchor='end', fill='mute')
    for i, (t, hh, c2) in enumerate(rows):
        pass
# flash
fx, fy = 40, 50
f.rect(fx, fy, 230, 330, fill='f', stroke='f', op=.06, r=10)
f.text(fx + 12, fy + 24, 'Flash (read-only)', size=13, weight=700); f.text(fx + 218, fy + 24, '0x0800_0000', size=11, anchor='end', fill='mute')
segs = [('vector table', 'f', 'reset + interrupt addresses'), ('.text', 'f', 'your code'), ('.rodata', 'f', 'const tables, strings'), ('.data image', 'c', 'initial values to copy')]
for i, (n, c2, sub) in enumerate(segs):
    f.box(fx + 14, fy + 44 + i * 68, 202, 54, n, c2, size=12.5, sub=sub)
# ram
rx, ry = 330, 50
f.rect(rx, ry, 230, 330, fill='c', stroke='c', op=.06, r=10)
f.text(rx + 12, ry + 24, 'SRAM', size=13, weight=700); f.text(rx + 218, ry + 24, '0x2000_0000', size=11, anchor='end', fill='mute')
f.box(rx + 14, ry + 44, 202, 54, '.data', 'c', size=12.5, sub='initialised globals')
f.box(rx + 14, ry + 112, 202, 54, '.bss', 'c', size=12.5, sub='zeroed globals')
f.rect(rx + 14, ry + 180, 202, 62, fill='none', stroke='line', r=8, dash='4 4')
f.text(rx + 115, ry + 206, 'free (often no heap)', size=11.5, anchor='middle', fill='mute')
f.arrow(rx + 115, ry + 238, rx + 115, ry + 214, stroke='mute')
f.box(rx + 14, ry + 252, 202, 60, 'stack', 'p', size=12.5, sub='grows down from the top')
# copy arrow
f.path(f'M {fx+216} {fy+44+3*68+27} C 300 {fy+260}, 300 {fy+80}, {rx+14} {ry+71}', stroke='c', arrow=True, dash='5 4')
f.text(300, 200, 'Reset_Handler', size=11, anchor='middle', fill='c')
f.text(300, 214, 'copies it', size=11, anchor='middle', fill='c')
# peripherals
px, py = 620, 50
f.rect(px, py, 230, 330, fill='k', stroke='k', op=.06, r=10)
f.text(px + 12, py + 24, 'Peripherals', size=13, weight=700); f.text(px + 218, py + 24, '0x4000_0000', size=11, anchor='end', fill='mute')
regs = [('GPIOA->MODER', 'pin directions'), ('GPIOA->IDR', 'pin inputs (button)'), ('GPIOA->ODR', 'pin outputs (LED)'), ('TIM2->CNT', 'timer counter'), ('USART1->DR', 'serial data')]
for i, (n, sub) in enumerate(regs):
    f.box(px + 14, py + 44 + i * 56, 202, 46, n, 'k', size=12, sub=sub)
f.line(20, 400, 860, 400)
f.text(20, 428, 'Reading or writing a peripheral address talks to hardware, not memory, so those accesses must be volatile.', size=12.5, mono=False)
f.text(20, 452, 'The linker script says where each section goes; the startup code fills .data and zeroes .bss before main runs.', size=12.5, fill='mute', mono=False)
f.save('c13-memory-map')
