from svg import Fig
f = Fig(880, 350)
f.text(20, 26, 'A hash map: hash the key to pick a bucket, then search that bucket\'s short list', size=14, weight=700, mono=False)
keys = [('"apple"', 'hash % 8 = 2'), ('"pear"', 'hash % 8 = 5'), ('"fig"', 'hash % 8 = 2')]
for i, (k, h) in enumerate(keys):
    y = 56 + i * 40
    f.box(20, y, 90, 30, k, 'f', size=12)
    f.text(124, y + 20, h, size=11.5, fill='mute')
f.text(300, 50, 'buckets', size=11, fill='mute')
for b in range(8):
    y = 58 + b * 34
    f.rect(300, y, 60, 28, fill='c', stroke='c', op=.10, r=4)
    f.text(330, y + 19, str(b), size=12, anchor='middle')
    if b not in (2, 5):
        f.text(372, y + 19, 'NULL', size=11, fill='dim')
def node(x, y, label, val):
    f.rect(x, y, 150, 28, fill='k', stroke='k', op=.12, r=4)
    f.text(x + 10, y + 19, f'{label}: {val}', size=11.5)
y2 = 58 + 2 * 34; y5 = 58 + 5 * 34
f.arrow(362, y2 + 14, 418, y2 + 14); node(420, y2, '"fig"', 7)
f.arrow(572, y2 + 14, 628, y2 + 14); node(630, y2, '"apple"', 3)
f.arrow(362, y5 + 14, 418, y5 + 14); node(420, y5, '"pear"', 5)
f.text(420, y2 - 8, 'collision: same bucket, chained', size=11, fill='bad')
f.text(20, 200, 'Average lookup: hash once,', size=12)
f.text(20, 220, 'compare 1 or 2 keys.', size=12)
f.text(20, 250, 'When count / buckets passes', size=12)
f.text(20, 270, '0.75, double the buckets and', size=12)
f.text(20, 290, 'move every entry (rehash).', size=12)
f.text(300, 340, 'Lists, stacks, queues, trees and heaps are the other shapes this lesson builds.', size=11.5, fill='mute')
f.save('c7-hashmap')
