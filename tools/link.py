#!/usr/bin/env python3
"""After adding lessons: put each written lesson's slug on the course map (src/data/curriculum.js)
and point every lesson's Next button at the next written lesson in course order."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUGS = dict(x.split() for x in '''
f1 c-hello
f2 types-and-variables
f3 operators-and-expressions
f4 control-flow
f5 functions-and-scope
f6 arrays-and-strings
f7 pointers
f8 input-output-and-files
f9 debugging-and-tooling
c1 dynamic-memory
c2 structs-unions-and-enums
c3 strings-done-safely
c4 the-preprocessor
c5 multi-file-programs
c6 function-pointers
c7 data-structures-in-c
c8 errors-and-robust-code
c9 c-standard-library
c10 posix-systems-programming
c11 concurrency-in-c
c12 modern-c
c13 embedded-c
c14 c-capstone
p1 cpp-refs
p2 classes-and-objects
p3 raii-and-smart-pointers
p4 operator-overloading
p5 inheritance-and-polymorphism
p6 templates-part-1
p7 containers-and-algorithms
p8 exceptions
p9 move-semantics
p10 generic-programming
p11 compile-time-programming
p12 modern-cpp
p13 concurrency-in-cpp
p14 design-and-testing
p15 performance
p16 cpp-capstone
k1 compilation-pipeline
k2 object-files-and-linking
k3 core-memory
k4 calling-conventions
k5 how-malloc-works
k6 undefined-behaviour
k7 reading-assembly
k8 cpp-object-model
k9 lifetimes-and-exceptions-underneath
k10 templates-underneath
k11 memory-model
k12 optimisation
k13 inside-the-toolchain'''.split('\n') if x)
LES = ROOT / 'src/pages/lessons'
cur = (ROOT / 'src/data/curriculum.js').read_text()
titles = dict(re.findall(r"\['(\w+)','([^']*)'", cur))
written = [m for m in SLUGS if (LES / f'{SLUGS[m]}.mdx').exists()]
# course map
Q = r"'(?:[^'\\]|\\.)*'"
for mid in SLUGS:
    pat = re.compile(r"\['" + mid + r"'((?:," + Q + r"){4})(?:,(null|" + Q + r"))?(?:,(" + Q + r"))?\]")
    def rep(m):
        val = f"'{SLUGS[mid]}'" if mid in written else 'null'
        tail = ',' + val + (',' + m.group(3) if m.group(3) else '')
        if tail == ',null': tail = ''
        return f"['{mid}'" + m.group(1) + tail + ']'
    cur, k = pat.subn(rep, cur)
    assert k == 1, mid
(ROOT / 'src/data/curriculum.js').write_text(cur)
# next links
for i, mid in enumerate(written):
    p = LES / f'{SLUGS[mid]}.mdx'
    s = p.read_text()
    if i + 1 < len(written):
        nm = written[i + 1]
        t = titles[nm].replace('"', "'")
        nxt = f'next:\n  href: lessons/{SLUGS[nm]}/\n  label: "Next: {t[0].lower() + t[1:] if not t[:2].isupper() else t}"\n'
    else:
        nxt = 'next:\n  href: "#track-f"\n  label: "Back to the course map"\n'
    s2 = re.sub(r'next:\n(?:  .*\n)+', nxt, s, count=1)
    if s2 != s: p.write_text(s2)
print(len(written), 'lessons written:', ' '.join(written))
