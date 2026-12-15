from svg import Fig
f = Fig(880, 330)
f.text(20, 26, 'A function pointer holds the address of code; a table of them is a dispatch table', size=14, weight=700, mono=False)
f.text(20, 56, 'static const Op OPS[] =', size=12.5)
rows = [('"+"', 'op_add'), ('"-"', 'op_sub'), ('"*"', 'op_mul'), ('"/"', 'op_div')]
for i, (sym, fn) in enumerate(rows):
    y = 70 + i * 44
    f.rect(20, y, 90, 36, fill='f', stroke='f', op=.12, r=4)
    f.text(65, y + 23, sym, size=12.5, anchor='middle')
    f.rect(110, y, 150, 36, fill='c', stroke='c', op=.12, r=4)
    f.text(185, y + 23, fn, size=12.5, anchor='middle')
    f.arrow(262, y + 18, 440, y + 18, stroke='mute')
    f.rect(444, y, 230, 36, fill='k', stroke='k', op=.10, r=4)
    f.text(458, y + 23, f'code of {fn}()', size=12)
f.text(20, 260, 'symbol', size=11, fill='mute'); f.text(110, 260, 'pointer to a function', size=11, fill='mute')
f.text(444, 260, 'machine code in the text segment', size=11, fill='mute')
f.text(20, 296, 'Look up "*" in the table, then call through the pointer: OPS[i].fn(a, b)', size=12.5)
f.text(20, 318, 'Adding an operator means adding one row, not another branch to a long if/else chain.', size=12, fill='mute')
f.save('c6-dispatch')
