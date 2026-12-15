from svg import Fig
f = Fig(880, 470)
f.text(20, 26, 'The goto cleanup pattern: acquire in order, release in reverse, one way out', size=14, weight=700, mono=False)
rows = [('buf = malloc(n)', 'c', 'if (!buf) goto done;'),
        ('in = fopen(src, "r")', 'c', 'if (!in) goto free_buf;'),
        ('out = fopen(dst, "w")', 'c', 'if (!out) goto close_in;'),
        ('copy, status = OK', 'ok', ''),
        ('close_out: fclose(out)', 'k', ''),
        ('close_in:  fclose(in)', 'k', ''),
        ('free_buf:  free(buf)', 'k', ''),
        ('done:      return status', 'f', '')]
X, W, H, G, Y0 = 40, 300, 34, 46, 48
ys = [Y0 + i * G for i in range(len(rows))]
for (t, col, tail), y in zip(rows, ys):
    f.rect(X, y, W, H, fill=col, stroke=col, op=.12, r=5)
    f.text(X + 14, y + 22, t, size=12.5)
    if tail: f.text(X + W + 14, y + 22, tail, size=11.5, fill='bad')
for i in range(len(rows) - 1):
    f.arrow(X + 24, ys[i] + H, X + 24, ys[i + 1], stroke='ok' if i >= 3 else 'mute')
# failure jumps: nested arcs on the right, no crossings
jumps = [(0, 7, 'nothing to undo yet'), (1, 6, 'undo step 1'), (2, 5, 'undo steps 2 and 1')]
for k, (a, b, why) in enumerate(jumps):
    xr = 600 + (2 - k) * 70
    y1, y2 = ys[a] + H / 2, ys[b] + H / 2
    f.path(f'M530,{y1} L{xr},{y1} L{xr},{y2} L{X + W + 2},{y2}', stroke='bad', arrow=True)
    f.text(xr + 6, (y1 + y2) / 2, why, size=10.5, fill='bad')
f.text(X + W + 14, ys[4] + 22, '', size=11)
f.text(20, ys[-1] + 66, 'A failure jumps to the first label that undoes something it actually got. Success falls through', size=12, fill='mute')
f.text(20, ys[-1] + 86, 'every label, so cleanup is written once, in reverse order, with one return. C++ automates this with RAII.', size=12, fill='mute')
f.save('c8-cleanup')
