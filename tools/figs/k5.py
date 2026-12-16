from svg import Fig
f = Fig(920, 580)
f.text(20, 26, 'Inside glibc malloc: chunks, free lists and the top of the heap', size=14, weight=700, mono=False)

# --- row 1: an allocated chunk and a free chunk
f.text(20, 58, 'A chunk in use', size=13, weight=700, mono=False)
f.rect(20, 86, 130, 40, fill='k', stroke='k', op=.12, r=4)
f.text(85, 110, 'size | A M P', size=12, anchor='middle')
f.rect(150, 86, 270, 40, fill='c', stroke='c', op=.12, r=4)
f.text(285, 110, 'your data (usable size)', size=12, anchor='middle')
f.arrow(150, 74, 150, 84)
f.text(156, 76, 'malloc returns this address', size=11, fill='mute')
f.lines(20, 146, ['size: the whole chunk, a multiple of 16',
                  'P = the chunk before this one is in use',
                  'M = it has its own mmap   A = not main arena'], size=11, fill='mute', gap=16)

f.text(480, 58, 'A free chunk', size=13, weight=700, mono=False)
cells = [('size', 72, 'k'), ('fd', 56, 'p'), ('bk', 56, 'p'), ('old data', 140, 'dim'), ('size', 72, 'k')]
x = 480
for lab, w, col in cells:
    f.rect(x, 86, w, 40, fill=col, stroke=col, op=.12 if col != 'dim' else .05, r=4)
    f.text(x + w / 2, 110, lab, size=12, anchor='middle')
    x += w
f.lines(480, 146, ['fd, bk: links to the next and previous free',
                   'chunk on the same list, stored in the data',
                   'the size copy at the end lets a neighbour',
                   'find this chunk\'s start, so the two merge'], size=11, fill='mute', gap=16)

# --- row 2: the heap
f.text(20, 236, 'The main heap: chunks back to back, grown upward with brk', size=13, weight=700, mono=False)
strip = [('in use', 70, 'c', False), ('free', 70, 'p', False), ('in use', 130, 'c', False),
         ('free', 130, 'p', False), ('in use', 70, 'c', False), ('top chunk', 290, 'f', True)]
x, centres = 20, []
for lab, w, col, dash in strip:
    f.rect(x, 330, w - 2, 44, fill=col, stroke=col, op=.14, r=4, dash='5 4' if dash else None)
    f.text(x + w / 2 - 1, 357, lab, size=12, anchor='middle')
    centres.append(x + w / 2 - 1)
    x += w
f.arrow(x - 2, 352, x + 70, 352)
f.text(x + 6, 392, 'brk', size=12, weight=700, fill='f')
f.text(centres[5], 392, 'new blocks are cut from here;', size=11, anchor='middle', fill='mute')
f.text(centres[5], 408, 'free space here goes back to the kernel', size=11, anchor='middle', fill='mute')

f.box(90, 258, 210, 44, 'tcache', 'p', size=12.5, sub='7 per size, fastest, never merged')
f.box(330, 258, 250, 44, 'unsorted, small, large bins', 'k', size=12.5, sub='free chunks merged with neighbours')
f.arrow(160, 302, centres[1], 328)
f.arrow(450, 302, centres[3], 328)
f.text(20, 392, 'heap start', size=11, fill='mute')

# --- row 3: mmap and the search order
f.text(20, 448, 'Big requests (128 KiB and up at first) skip the heap', size=13, weight=700, mono=False)
f.box(20, 462, 300, 46, 'its own mmap: one chunk, M bit set', 'f', size=12, sub='whole pages; free() unmaps it at once')
f.text(340, 480, 'freeing one raises the threshold to its size,', size=11, fill='mute')
f.text(340, 496, 'so the next request that size uses the heap', size=11, fill='mute')
f.text(20, 540, 'malloc(n) looks in order:', size=12, weight=700)
f.text(20, 560, 'tcache → bin of that size → unsorted → bigger bins → top chunk → grow with brk, or mmap', size=11.5, fill='mute')
f.save('k5-malloc')
