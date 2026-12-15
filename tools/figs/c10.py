from svg import Fig
f = Fig(880, 420)
f.text(20, 26, 'How a shell runs  echo hi | upper : fork twice, connect a pipe, exec each side', size=14, weight=700, mono=False)
# shell
f.box(330, 46, 220, 52, 'shell (parent)', 'f', size=13, sub='pipe(fd); fork(); fork(); wait')
# children
f.box(60, 150, 260, 52, 'child 1: echo hi', 'c', size=13, sub='dup2(fd[1], 1); exec echo')
f.box(560, 150, 260, 52, 'child 2: upper', 'c', size=13, sub='dup2(fd[0], 0); exec upper')
f.arrow(400, 98, 220, 148, stroke='mute'); f.text(250, 128, 'fork', size=11, fill='mute')
f.arrow(480, 98, 660, 148, stroke='mute'); f.text(600, 128, 'fork', size=11, fill='mute')
# pipe
f.rect(355, 158, 170, 36, fill='k', stroke='k', op=.14, r=18)
f.text(440, 181, 'pipe (kernel buffer)', size=11.5, anchor='middle')
f.arrow(320, 176, 353, 176, stroke='k'); f.arrow(527, 176, 558, 176, stroke='k')
# fd tables
def table(x, title, rows):
    f.text(x, 246, title, size=12, weight=700)
    for i, (fd, what, col) in enumerate(rows):
        y = 256 + i * 30
        f.rect(x, y, 40, 24, fill=col, stroke=col, op=.12, r=4); f.text(x + 20, y + 17, fd, size=12, anchor='middle')
        f.text(x + 50, y + 17, what, size=11.5, fill='mute' if col == 'line' else 'ink')
table(60, 'child 1 file descriptors', [('0', 'terminal (keyboard)', 'line'), ('1', 'pipe write end  <- was terminal', 'k'), ('2', 'terminal (errors)', 'line')])
table(560, 'child 2 file descriptors', [('0', 'pipe read end   <- was keyboard', 'k'), ('1', 'terminal (screen)', 'line'), ('2', 'terminal (errors)', 'line')])
f.text(20, 368, 'Neither program knows about the pipe: echo writes to fd 1 and upper reads fd 0, as always.', size=12)
f.text(20, 390, 'Every process must close the pipe ends it does not use, or the reader never sees end-of-file.', size=12, fill='mute')
f.save('c10-pipeline')
