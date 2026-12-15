from svg import Fig
f = Fig(880, 460)
f.text(20, 26, 'A data race: two threads run  counter = counter + 1  and one update is lost', size=14, weight=700, mono=False)
# left: the race
def lane(x, title, col):
    f.box(x, 46, 150, 34, title, col, size=12.5)
f.text(20, 66, 'time', size=11, fill='mute'); f.arrow(30, 76, 30, 300, stroke='mute')
lane(60, 'thread A', 'c'); lane(240, 'thread B', 'p')
f.box(420, 46, 120, 34, 'counter', 'k', size=12.5)
steps = [('A', 'load  r = 5', '5'), ('B', 'load  r = 5', '5'), ('A', 'add   r = 6', '5'), ('B', 'add   r = 6', '5'), ('A', 'store 6', '6'), ('B', 'store 6', '6')]
for i, (who, op, val) in enumerate(steps):
    y = 96 + i * 34
    x = 60 if who == 'A' else 240
    col = 'c' if who == 'A' else 'p'
    f.rect(x, y, 150, 26, fill=col, stroke=col, op=.12, r=5); f.text(x + 12, y + 18, op, size=12)
    f.rect(420, y, 120, 26, fill='k', stroke='k', op=.08, r=5); f.text(480, y + 18, val, size=12.5, anchor='middle', weight=700 if i == 5 else 400, fill='bad' if i == 5 else 'ink')
f.text(60, 326, 'Both read 5 before either wrote, so two increments made 6, not 7.', size=12, fill='bad', mono=False)
f.text(60, 346, 'The result depends on timing: it can be right a million times, then wrong.', size=12, fill='mute', mono=False)
# right: with a mutex
f.text(600, 66, 'with a mutex', size=13, weight=700, mono=False)
rows = [('A', 'lock', 'c'), ('A', 'load 5, add, store 6', 'c'), ('A', 'unlock', 'c'), ('B', 'lock (waited)', 'p'), ('B', 'load 6, add, store 7', 'p'), ('B', 'unlock', 'p')]
for i, (who, op, col) in enumerate(rows):
    y = 96 + i * 34
    f.rect(600, y, 250, 26, fill=col, stroke=col, op=.12, r=5); f.text(612, y + 18, f'{who}: {op}', size=12)
f.text(600, 326, 'The lock makes the three steps one', size=12, fill='ok', mono=False)
f.text(600, 346, 'indivisible step: the answer is 7.', size=12, fill='ok', mono=False)
f.line(20, 372, 860, 372)
f.text(20, 400, 'Three tools fix a race: a mutex around the shared data, an atomic operation that does the', size=12.5, mono=False)
f.text(20, 422, 'read-modify-write in one instruction, or not sharing at all (each thread keeps its own copy, then merge).', size=12.5, mono=False)
f.save('c11-race')
