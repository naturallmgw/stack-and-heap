from svg import Fig
f = Fig(880, 400)
f.text(20, 26, 'The C standard library: about 30 headers, and these few do most of the work', size=14, weight=700, mono=False)
groups = [
  ('stdio.h', 'c', ['printf  snprintf  scanf', 'fopen  fgets  fread  fclose']),
  ('stdlib.h', 'c', ['malloc  free  qsort  bsearch', 'strtol  strtod  rand  exit']),
  ('string.h', 'c', ['strlen  strcmp  strchr', 'memcpy  memmove  memset']),
  ('math.h', 'f', ['sqrt  pow  fmod  hypot', 'floor  round  isnan  INFINITY']),
  ('time.h', 'f', ['time  gmtime  localtime', 'strftime  mktime  clock']),
  ('ctype.h', 'f', ['isalpha  isdigit  isspace', 'toupper  tolower']),
  ('stdint.h / inttypes.h', 'k', ['int32_t  uint64_t  SIZE_MAX', 'PRId64  strtoimax']),
  ('stdbool.h / stddef.h', 'k', ['bool  true  false', 'size_t  NULL  offsetof']),
  ('errno.h / assert.h', 'k', ['errno  ERANGE  strerror', 'assert  static_assert']),
  ('setjmp.h / signal.h', 'p', ['setjmp  longjmp', 'signal  raise']),
  ('threads.h / stdatomic.h', 'p', ['thrd_create  mtx_lock', 'atomic_int  (see C 11)']),
  ('limits.h / float.h', 'p', ['INT_MAX  CHAR_BIT', 'DBL_EPSILON  DBL_MAX']),
]
for i, (h, col, rows) in enumerate(groups):
    x = 20 + (i % 3) * 286; y = 48 + (i // 3) * 82
    f.rect(x, y, 274, 72, fill=col, stroke=col, op=.10, r=6)
    f.text(x + 12, y + 22, h, size=13, weight=700)
    f.text(x + 12, y + 42, rows[0], size=11.5, fill='mute')
    f.text(x + 12, y + 60, rows[1], size=11.5, fill='mute')
f.text(20, 384, 'Everything here is available on any hosted C implementation; POSIX adds files, processes and sockets on top (C 10).', size=12, fill='mute')
f.save('c9-stdlib')
