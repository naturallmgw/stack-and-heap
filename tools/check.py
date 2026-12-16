#!/usr/bin/env python3
"""Compile and run every <Run> block in the lessons and compare with the output shown.

  python3 tools/check.py                 # all lessons
  python3 tools/check.py pointers ...    # only these slugs
  python3 tools/check.py --fill pointers # write real output into fences that say FILL

A <Run> holds a ```c or ```cpp fence, then a ```text fence with what it prints.
Props read here: lang (c|cpp), flags, stdin (in 'single quotes' if it holds a "), check ("skip" to only compile, "nowarn" to allow warnings).
Also checks that every <Fig name> exists and every <Quiz> answer index is in range.
"""
import json, os, re, subprocess, sys, tempfile, pathlib
FILL = '--fill' in sys.argv
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES = ROOT / 'src/pages/lessons'
FIGS = ROOT / 'src/figs'
RUN = re.compile(r'<Run\b((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>(.*?)</Run>', re.S)
PROP = re.compile(r'(\w+)=(?:"([^"]*)"|\'([^\']*)\')')  # "double" or 'single' quotes (stdin with " in it)
FENCE = re.compile(r'```(\w+)[^\n]*\n(.*?)\n```', re.S)

def check_file(path):
    src = path.read_text()
    errs, n, fills = [], 0, []
    for m in RUN.finditer(src):
        props = {k: a or b for k, a, b in PROP.findall(m.group(1))}
        fences = FENCE.findall(m.group(2))
        title = props.get('title', '?')
        if len(fences) < 2:
            errs.append(f'{title}: needs a code fence and an output fence'); continue
        (lang, code), (_, want) = fences[0], fences[1]
        n += 1
        cpp = props.get('lang', 'c') == 'cpp'
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'example.cpp' if cpp else 'example.c')
            open(f, 'w').write(code + '\n')
            exe = os.path.join(d, 'a.out')
            cmd = (['g++', '-std=c++23'] if cpp else ['gcc', '-std=c17']) + ['-O2', '-Wall', '-Wextra', f, '-o', exe] + props.get('flags', '').split()
            if not cpp: cmd.append('-lm')
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode:
                errs.append(f'{title}: does not compile\n{r.stderr[:1500]}'); continue
            if r.stderr.strip() and 'nowarn' not in props.get('check', ''):
                errs.append(f'{title}: warnings\n{r.stderr[:1500]}')
            if props.get('check', '').startswith('skip'):
                if want.strip() == 'FILL': errs.append(f'{title}: check="skip" output must be written by hand (sample run)')
                continue
            try:
                p = subprocess.run([exe], input=props.get('stdin', '').replace('\\n', '\n'), capture_output=True, text=True, timeout=20, cwd=d)
            except subprocess.TimeoutExpired:
                errs.append(f'{title}: timed out'); continue
            got = (p.stdout + p.stderr).rstrip().replace(f, 'example.c' if not cpp else 'example.cpp').replace(exe, './a.out')
            if 'asan' in props.get('check', ''):   # sanitizer reports: hide run-to-run noise
                got = re.sub(r'==\d+==', '==1==', got)
                got = re.sub(r'0x[0-9a-f]{8,}', '0x...', got)
                got = got.split('Shadow bytes')[0].rstrip()
                got = '\n'.join(l for l in got.split('\n') if not re.match(r'\s+#\d+ 0x\.\.\. in (__libc|_start)', l))
            if FILL and want.strip() == 'FILL':
                fills.append((m.group(0), m.group(0).replace('```text\nFILL\n```', '```text\n' + got + '\n```', 1)))
                print(f'--- {title} (exit {p.returncode})\n{got}')
            elif got != want.rstrip():
                errs.append(f'{title}: output differs (exit {p.returncode})\n--- shown\n{want.rstrip()}\n--- got\n{got}')
    for name in re.findall(r'<Fig name="([^"]+)"', src):
        if not (FIGS / f'{name}.svg').exists(): errs.append(f'missing figure {name}')
    nq = 0
    for q in re.findall(r'<Quiz q=\{(\[.*?\])\}\s*/>', src, re.S):
        try:
            data = json.loads(subprocess.run(['node', '-e', f'process.stdout.write(JSON.stringify({q}))'], capture_output=True, text=True).stdout)
            for x in data:
                nq += 1
                if not (0 <= x['a'] < len(x['o'])): errs.append(f'quiz answer out of range: {x["q"]}')
        except Exception as e:
            errs.append(f'quiz does not parse: {e}')
    if fills:
        for a, b in fills: src = src.replace(a, b, 1)
        path.write_text(src)
    sol = src.count('<details>')
    return n, nq, sol, errs

def main():
    only = set(a for a in sys.argv[1:] if not a.startswith('--'))
    bad = 0
    for path in sorted(LES.glob('*.mdx')):
        if only and path.stem not in only: continue
        n, nq, sol, errs = check_file(path)
        print(f'{path.stem}: {n} programs, {nq} quiz questions, {sol} solutions, {len(errs)} problems')
        for e in errs: print('  ' + e.replace('\n', '\n    '))
        bad += len(errs)
    sys.exit(1 if bad else 0)

main()
