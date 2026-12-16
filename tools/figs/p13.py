from svg import Fig
f = Fig(920, 420)
f.text(20, 26, 'A job queue: one lock guards the queue, a condition variable wakes idle workers', size=14, weight=700, mono=False)
f.box(20, 66, 170, 60, 'main thread', col='c', size=13, sub='submit(job) -> future')
f.arrow(194, 96, 236, 96, stroke='mute')
f.rect(240, 52, 290, 92, fill='p', stroke='p', op=.05, dash='5 4')
f.text(254, 72, 'queue  (mutex + condition_variable)', size=11.5, fill='p')
f.cells(254, 84, ['job', 'job', 'job', 'job'], w=62, h=32, col='p', size=12)
f.text(254, 136, 'push: lock, add, unlock, notify_one', size=11, fill='mute')
for i, y in enumerate((52, 112, 172)):
    f.box(600, y, 210, 46, f'worker {i+1}  (jthread)', col='k', size=12.5, sub='wait, pop, run job')
    f.arrow(534, 98, 596, y + 23, stroke='mute')
f.path('M 600 205 C 430 236, 230 226, 110 132', stroke='ok', arrow=True, dash='5 4')
f.text(250, 260, 'the future receives the return value, or the exception the job threw', size=12, fill='ok', mono=False)
f.line(20, 272, 900, 272)
f.text(20, 298, 'Clean shutdown, in order', size=13, weight=700, mono=False)
steps = [('1. close()', 'refuse new jobs, notify_all'), ('2. drain or discard', 'run what is queued, or drop it'), ('3. destructor', 'every jthread joins: no thread leaks')]
for i, (a, b) in enumerate(steps):
    x = 20 + i * 300
    f.box(x, 312, 280, 56, a, col='c', size=13, sub=b)
    if i < 2: f.arrow(x + 282, 340, x + 298, 340, stroke='mute')
f.text(20, 400, 'Workers wait on the condition variable with the lock released, so an idle pool uses no CPU at all.', size=12.5, fill='mute', mono=False)
f.save('p13-job-queue')
