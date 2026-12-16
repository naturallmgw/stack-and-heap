from svg import Fig
f = Fig(920, 540)
f.text(20, 26, 'Undefined behaviour: what the standard promises, and what the optimiser does with it', size=14, weight=700, mono=False)

# --- row 1: four kinds of behaviour
f.text(20, 60, 'Four kinds of behaviour, from "always the same" to "no rules at all"', size=13, weight=700, mono=False)
kinds = [('defined', 'ok', 'every compiler agrees', '-7 / 2 is -3'),
         ('implementation-defined', 'c', 'each compiler picks one,', 'and documents it: -7 >> 1'),
         ('unspecified', 'f', 'one of a few answers,', 'unannounced: f(a(), b())'),
         ('undefined', 'bad', 'no requirements at all:', 'INT_MAX + 1, a[4] of int a[4]')]
x = 20
for name, col, l1, l2 in kinds:
    f.rect(x, 76, 212, 92, fill=col, stroke=col, op=.12, r=6)
    f.text(x + 106, 100, name, size=13, weight=700, anchor='middle')
    f.text(x + 106, 126, l1, size=11, anchor='middle', fill='mute')
    f.text(x + 106, 146, l2, size=11, anchor='middle', fill='mute')
    x += 222
f.arrow(30, 184, 890, 184)
f.text(460, 202, 'less and less the program can rely on', size=11, anchor='middle', fill='mute')

# --- row 2: how an optimiser uses UB
f.text(20, 244, 'How the optimiser uses it: it assumes undefined things never happen', size=13, weight=700, mono=False)
steps = [('you write', 'if (b > 0 && a + b < a)', 'return -1;', 'k'),
         ('the rule says', 'signed + never overflows', 'in a correct program', 'p'),
         ('so it concludes', 'a + b < a is false', 'whenever b > 0', 'p'),
         ('and emits', 'no check at all:', 'return a + b;', 'bad')]
x = 20
for head, l1, l2, col in steps:
    f.rect(x, 262, 200, 92, fill=col, stroke=col, op=.12, r=6)
    f.text(x + 100, 284, head, size=11, anchor='middle', fill='mute', mono=False)
    f.text(x + 100, 310, l1, size=12, anchor='middle')
    f.text(x + 100, 332, l2, size=12, anchor='middle')
    if x < 600: f.arrow(x + 202, 308, x + 228, 308)
    x += 230
f.text(20, 380, 'The same reasoning deletes a loop bound that reads past an array, keeps a stale value', size=11, fill='mute')
f.text(20, 396, 'that an int * "can\'t" share with a float *, and turns a returned local\'s address into NULL.', size=11, fill='mute')

# --- row 3: sanitizers
f.text(20, 436, 'Sanitizers: let the compiler add checks instead, and run the program', size=13, weight=700, mono=False)
f.rect(20, 452, 430, 70, fill='ok', stroke='ok', op=.10, r=6)
f.text(36, 476, '-fsanitize=undefined (UBSan)', size=12, weight=700)
f.text(36, 496, 'a check before each risky step: overflow, shifts,', size=11, fill='mute')
f.text(36, 512, 'array bounds, bad bools, null arguments', size=11, fill='mute')
f.rect(470, 452, 430, 70, fill='ok', stroke='ok', op=.10, r=6)
f.text(486, 476, '-fsanitize=address (ASan)', size=12, weight=700)
f.text(486, 496, 'poisoned bytes around every object: overflows,', size=11, fill='mute')
f.text(486, 512, 'use after free, double free, leaks', size=11, fill='mute')
f.save('k6-ub')
