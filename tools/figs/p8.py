from svg import Fig
f = Fig(920, 420)
f.text(20, 26, 'A throw leaves every function between it and the matching catch, running destructors on the way out', size=14, weight=700, mono=False)
frames = [('main()', 'try { load_config(path); } catch (const ConfigError &e) { ... }', 'p'),
          ('load_config(path)', 'std::ifstream file;   std::vector<Setting> all;', 'c'),
          ('parse_line(text)', 'std::string key;   Lock guard(m);', 'c'),
          ('parse_number(s)', 'throw ConfigError("line 7: not a number");', 'bad')]
for i, (name, body, col) in enumerate(frames):
    y = 50 + i * 78
    f.rect(20, y, 600, 62, fill=col, stroke=col, op=.08)
    f.text(36, y + 24, name, size=13, weight=700)
    f.text(36, y + 46, body, size=12, fill='mute')
f.text(330, 380, 'call stack grows downwards', size=11.5, fill='mute', mono=False, anchor='middle')
f.path('M 650 330 C 700 300, 700 260, 650 240', stroke='bad', arrow=True)
f.path('M 650 236 C 700 210, 700 170, 650 160', stroke='bad', arrow=True)
f.path('M 650 156 C 700 130, 700 100, 650 84', stroke='bad', arrow=True)
f.text(710, 286, '~Lock releases m', size=12, fill='bad')
f.text(710, 304, '~string frees key', size=12, fill='bad')
f.text(710, 196, '~vector frees all', size=12, fill='bad')
f.text(710, 214, '~ifstream closes file', size=12, fill='bad')
f.text(710, 120, 'catch matches', size=12, fill='ok')
f.text(710, 138, 'ConfigError: handled', size=12, fill='ok')
f.text(20, 400, 'Nothing leaks, because every resource is owned by an object whose destructor runs during unwinding (RAII, C++ 3).', size=12.5, mono=False)
f.save('p8-unwind')
