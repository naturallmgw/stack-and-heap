// Stack & Heap: interactive parts of the site.
// Plain script, no build step: lesson widgets, progress, copy buttons and the course map drawing.
{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const store={get(k,d){try{const v=JSON.parse(localStorage.getItem(k));return v??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
let done=new Set(store.get('sh-done',[]));

// tiny highlighter for C, C++ and shell
const KW=new Set('int char void return if else for while do switch case break continue const static struct union enum typedef sizeof unsigned signed long short float double bool auto class public private protected virtual override final template typename namespace using new delete nullptr true false this operator noexcept constexpr consteval extern inline volatile goto default'.split(' '));
function hl(src,lang){
  if(lang==='sh')return src.split('\n').map(l=>l.startsWith('$ ')?`<span class="pr">$ </span><b>${esc(l.slice(2))}</b>`:`<span class="so">${esc(l)}</span>`).join('\n');
  if(lang!=='c'&&lang!=='cpp')return esc(src);
  const re=/(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(^[ \t]*#\w+)|(\b\d[\w.]*)|([A-Za-z_]\w*)/gm;
  let out='',last=0,m;
  while((m=re.exec(src))){
    out+=esc(src.slice(last,m.index));
    const t=esc(m[0]);
    out+=m[1]?`<span class="h-c">${t}</span>`:m[2]?`<span class="h-s">${t}</span>`:m[3]?`<span class="h-p">${t}</span>`:m[4]?`<span class="h-n">${t}</span>`:KW.has(m[0])?`<span class="h-k">${t}</span>`:t;
    last=re.lastIndex;
  }
  return out+esc(src.slice(last));
}
const block=(src,lang)=>`<div class="cb"><button class="copy" type="button">Copy</button><pre data-lang="${lang}"><code>${hl(src,lang)}</code></pre></div>`;

// build pipeline explorer
const PIPE=[
{k:'Preprocess',cmd:'gcc -E hello.c -o hello.i',io:'hello.c → hello.i, still C but far longer',n:'The preprocessor handles every line that starts with #. #include <stdio.h> is replaced by the whole header, so your 6-line file becomes hundreds of lines of plain C. Nothing checks your code yet.',lang:'c',out:String.raw`/* ...hundreds of lines from stdio.h... */
extern int printf (const char *__restrict __format, ...);
/* ... */
int main(void) {
    printf("Hello, World!\n");
    return 0;
}`},
{k:'Compile',cmd:'gcc -S hello.i -o hello.s',io:'hello.i → hello.s, assembly for your CPU',n:'The compiler checks your C and translates it into assembly. Notice it calls puts, not printf: the string has no % and ends in \\n, so the compiler swaps in the simpler function. That is allowed because the program behaves exactly the same, which is called the as-if rule. (GCC on x86-64, no optimisation, trimmed.)',lang:'txt',out:String.raw`.LC0:
        .string "Hello, World!"
main:
        pushq   %rbp
        movq    %rsp, %rbp
        leaq    .LC0(%rip), %rax
        movq    %rax, %rdi
        call    puts@PLT
        movl    $0, %eax
        popq    %rbp
        ret`},
{k:'Assemble',cmd:'gcc -c hello.s -o hello.o',io:'hello.s → hello.o, machine code plus a list of names',n:'The assembler turns each instruction into bytes and records symbols: names this file defines and names it still needs. nm lists them. T means main is defined here, in the text (code) section. U means puts is undefined here, so something else must supply it.',lang:'sh',out:`$ nm hello.o
0000000000000000 T main
                 U puts`},
{k:'Link',cmd:'gcc hello.o -o hello',io:'hello.o + start-up code + C library → hello',n:'The linker joins your object file with the C runtime start-up code (which is what actually calls main) and arranges for puts to be found in the shared C library when the program loads. A name nobody defines gives the classic "undefined reference" error at this step.',lang:'sh',out:`$ nm hello | grep -E ' main$|puts'
0000000000001139 T main
                 U puts@GLIBC_2.2.5`},
{k:'Run',cmd:'./hello',io:'hello → a running process',n:'The operating system loads the file into memory, the dynamic linker loads the C library, the start-up code calls main, and main\'s return value becomes the exit status your shell reads with echo $?. (Addresses in these outputs will differ on your machine.)',lang:'sh',out:`$ ./hello
Hello, World!
$ echo $?
0`}];
function pipe(el){
  el.innerHTML=`<div class="pp-steps" role="tablist">${PIPE.map((s,i)=>`<button type="button" role="tab" data-i="${i}" aria-selected="false"><i>${i+1}</i>${esc(s.k)}</button>`).join('')}</div><div class="pp-panel" role="tabpanel"></div>`;
  const pick=i=>{const s=PIPE[i];
    $$('[role=tab]',el).forEach(b=>b.setAttribute('aria-selected',+b.dataset.i===i));
    $('.pp-panel',el).innerHTML=`<p class="pp-io">${esc(s.io)}</p><p>${esc(s.n)}</p><p class="cap">Stop after this step</p>${block('$ '+s.cmd,'sh')}<p class="cap">What comes out</p>${block(s.out,s.lang)}`;};
  el.addEventListener('click',e=>{const b=e.target.closest('[role=tab]');if(b)pick(+b.dataset.i)});
  el.addEventListener('keydown',e=>{const b=e.target.closest('[role=tab]');if(!b)return;const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;const i=(+b.dataset.i+d+PIPE.length)%PIPE.length;pick(i);$(`[data-i="${i}"]`,el).focus();e.preventDefault()});
  pick(0);
}

// step-through memory diagrams. cell: [name, value, address, note, changed]
const A='0x7ffc1a4c',B='0x7ffc1a44',P='0x7ffc1a38',MF="main's stack frame";
const fr=(c,t=MF)=>({t,c});
const STEP={
refs:{lang:'cpp',code:String.raw`#include <iostream>

int main() {
    int score = 10;
    int* p = &score;   // pointer: holds the address of score
    int& r = score;    // reference: another name for score

    *p += 5;           // score is now 15
    r  += 5;           // score is now 20

    int bonus = 100;
    p = &bonus;        // p now points at bonus
    r = bonus;         // NOT a re-point: copies 100 into score

    std::cout << score << ' ' << *p << '\n';
}`,steps:[
{l:3,r:[fr([['score','10',A,'',1]])],n:"score is an int in main's stack frame. The address is made up; yours will be different on every run."},
{l:4,r:[fr([['score','10',A],['p',A,P,'points to score',1]])],n:"p is a separate variable, 8 bytes on a 64-bit machine, and its value is score's address."},
{l:5,r:[fr([['score','10',A,'also called r',1],['p',A,P,'points to score']])],n:'r gets no box of its own. It is simply a second name for score. The compiler may keep an address behind the scenes, but your code can never see or change it.'},
{l:7,r:[fr([['score','15',A,'also called r',1],['p',A,P,'points to score']])],n:'*p means "the thing p points to", so this adds 5 to score.'},
{l:8,r:[fr([['score','20',A,'also called r',1],['p',A,P,'points to score']])],n:'r is score, so r += 5 changes score directly. No * needed.'},
{l:10,r:[fr([['score','20',A,'also called r'],['p',A,P,'points to score'],['bonus','100',B,'',1]])],n:'A new local variable, bonus.'},
{l:11,r:[fr([['score','20',A,'also called r'],['p',B,P,'points to bonus',1],['bonus','100',B]])],n:"A pointer can be re-pointed. p now holds bonus's address."},
{l:12,r:[fr([['score','100',A,'also called r',1],['p',B,P,'points to bonus'],['bonus','100',B]])],n:"Here's the trap. A reference can never be re-pointed, so r = bonus copies bonus's value into score."},
{l:14,r:[fr([['score','100',A,'also called r'],['p',B,P,'points to bonus'],['bonus','100',B]])],o:'100 100',n:'score is 100, and *p is bonus, also 100.'}]},
mem:{lang:'c',code:String.raw`#include <stdio.h>
#include <stdlib.h>

int counter = 0;            // .bss  (starts at zero)
int limit = 100;            // .data (starts with a value)
const char *msg = "hi";     // msg in .data, "hi" in .rodata

int square(int x) {         // the code itself lives in .text
    int result = x * x;     // stack: square's frame
    return result;
}

int main(void) {
    int local = 5;                        // stack: main's frame
    int *nums = malloc(4 * sizeof *nums); // nums on the stack, block on the heap
    if (!nums) return 1;
    nums[0] = square(local);
    printf("%d\n", nums[0]);
    free(nums);                           // block goes back to the allocator
    return 0;
}`,steps:[]}};
{
  const G={t:'Globals',k:'g',c:[['counter','0','0x4c0034','.bss'],['limit','100','0x4c0010','.data'],['msg','0x402004','0x4c0018','points to "hi" in .rodata']]};
  const L=['local','5','0x7ffe3a5c'],N=['nums','0x1f3b2a0','0x7ffe3a50','points to the heap block'],H0='0x1f3b2a0';
  const heap=c=>({t:'Heap',k:'h',c}),sq=c=>({t:"square's stack frame",c});
  STEP.mem.steps=[
  {l:12,r:[fr([]),heap([]),G],n:'Before main runs, the loader has already set up the globals: counter in .bss (zeroed for free), limit and msg in .data, and the text "hi" in read-only .rodata.'},
  {l:13,r:[fr([[...L,'',1]]),heap([]),G],n:"local lives in main's stack frame."},
  {l:14,r:[fr([L,[...N,1]]),heap([['nums[0..3]','? ? ? ?',H0,'16 bytes from malloc, not set yet',1]]),G],n:'malloc asks the allocator for 16 bytes. The pointer nums lives on the stack; the block it points to lives on the heap.'},
  {l:16,r:[sq([['x','5','0x7ffe3a2c','a copy of local',1]]),fr([L,N]),heap([['nums[0..3]','? ? ? ?',H0]]),G],n:"Calling square pushes a new frame on top of main's. x is a copy of local, so changing x would not change local."},
  {l:8,r:[sq([['x','5','0x7ffe3a2c','a copy of local'],['result','25','0x7ffe3a28','',1]]),fr([L,N]),heap([['nums[0..3]','? ? ? ?',H0]]),G],n:"result is another local in square's frame."},
  {l:9,r:[sq([['x','5','0x7ffe3a2c','a copy of local'],['result','25','0x7ffe3a28']]),fr([L,N]),heap([['nums[0..3]','? ? ? ?',H0]]),G],n:'return copies the value 25 back to the caller.'},
  {l:16,r:[fr([L,N]),heap([['nums[0..3]','25 ? ? ?',H0,'',1]]),G],n:"square's frame is popped and 25 lands in nums[0] on the heap. result no longer exists, so a pointer to it would now be dangling."},
  {l:17,r:[fr([L,N]),heap([['nums[0..3]','25 ? ? ?',H0]]),G],o:'25',n:'printf reads nums[0] from the heap and prints it.'},
  {l:18,r:[fr([L,['nums','0x1f3b2a0','0x7ffe3a50',"dangling: don't use it now",1]]),heap([['(freed)','',H0,'back with the allocator',1]]),G],o:'25',n:'free hands the block back. nums still holds the old address, so using it now would be a use-after-free bug. Setting nums = NULL right after free is a good habit.'},
  {l:19,r:[fr([]),heap([]),G],o:'25',n:"main returns 0 and its frame is popped. When the process ends, the operating system takes back all of its memory."}];
}
function stepper(el){
  const d=STEP[el.dataset.s];let i=0;
  const lines=hl(d.code,d.lang).split('\n');
  el.innerHTML=`<div class="sp-code"><pre>${lines.map((l,k)=>`<span class="ln" data-k="${k}"><i>${k+1}</i>${l||' '}</span>`).join('')}</pre></div>
<div><div class="sp-mem"></div><div class="sp-out"><span>Output</span><code></code></div><p class="sp-note" aria-live="polite"></p>
<div class="sp-ctl"><button type="button" data-a="-1">Back</button><button type="button" data-a="1" class="pri">Next line</button><button type="button" data-a="0">Restart</button><span class="sp-n"></span></div></div>`;
  const cell=c=>`<div class="cell${c[4]?' ch':''}"><span class="cn">${esc(c[0])}</span><span class="cv">${esc(c[1])}</span><span class="ca">${esc(c[2]||'')}</span>${c[3]?`<span class="cx">${esc(c[3])}</span>`:''}</div>`;
  const show=()=>{const s=d.steps[i];
    $$('.ln',el).forEach(x=>x.classList.toggle('on',+x.dataset.k===s.l));
    $('.sp-mem',el).innerHTML=s.r.map(g=>`<div class="rg ${g.k||''}"><p class="rt">${esc(g.t)}</p>${g.c.length?g.c.map(cell).join(''):'<p class="empty">empty</p>'}</div>`).join('');
    $('.sp-out code',el).textContent=s.o||'';
    $('.sp-note',el).textContent=s.n;
    $('.sp-n',el).textContent=`Step ${i+1} of ${d.steps.length}`;
    $('[data-a="-1"]',el).disabled=i===0;$('[data-a="1"]',el).disabled=i===d.steps.length-1;};
  el.addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;const a=+b.dataset.a;i=a===0?0:Math.max(0,Math.min(d.steps.length-1,i+a));show()});
  show();
}

// memory map
const MAP=[
{k:'Stack',h:3,g:'grows down',d:'One frame for every function call that is still running: its parameters, local variables and return address. A frame is pushed on each call and popped on return, so it cleans itself up. It is small: often 8 MB on Linux and 1 MB on Windows for the main thread.',ex:'local, nums, x and result'},
{gap:1,h:1.6},
{k:'Shared libraries',h:1.4,d:'Where the loader maps the C library and other shared libraries. Large malloc requests and mmap calls also land in this area.',ex:'the code for printf and puts'},
{gap:1,h:1.4},
{k:'Heap',h:2.2,g:'grows up',d:'Memory you ask for while the program runs, with malloc in C or new in C++. It lives until you free it, however many function calls come and go.',ex:'the 16-byte block that nums points to'},
{k:'.bss',h:1,d:'Globals and statics that start at zero. The file only records how big they are, and the operating system hands over zeroed pages.',ex:'counter'},
{k:'.data',h:1,d:'Globals and statics that start with a value other than zero. Those starting values are stored inside the executable.',ex:'limit and msg'},
{k:'.rodata',h:1,d:'Read-only data such as string literals. Writing to it crashes the program.',ex:'"hi" and "%d\\n"'},
{k:'.text',h:1.4,d:'Your compiled machine code. It is read-only and executable.',ex:'main and square'}];
function memmap(el){
  el.innerHTML=`<div><p class="mm-end">High addresses</p><div class="mm-bar">${MAP.map((r,i)=>r.gap?`<div class="mm-gap" style="flex-grow:${r.h}"></div>`:`<button type="button" class="mm-r" data-i="${i}" aria-pressed="false" style="flex-grow:${r.h}"><b>${esc(r.k)}</b>${r.g?`<span>${esc(r.g)}</span>`:''}</button>`).join('')}</div><p class="mm-end">Low addresses</p></div><div class="mm-d" aria-live="polite"></div>`;
  const pick=i=>{const r=MAP[i];$$('.mm-r',el).forEach(b=>b.setAttribute('aria-pressed',+b.dataset.i===i));
    $('.mm-d',el).innerHTML=`<h3>${esc(r.k)}</h3><p>${esc(r.d)}</p><p class="ex"><b>In the program below:</b> ${esc(r.ex)}</p>`;};
  el.addEventListener('click',e=>{const b=e.target.closest('.mm-r');if(b)pick(+b.dataset.i)});
  pick(0);
}

// quizzes
const QUIZ={
hello:[
{q:'Which step replaces #include <stdio.h> with the contents of the header?',o:['The compiler','The preprocessor','The linker','The loader'],a:1,w:'The preprocessor handles # lines before the compiler ever sees your code.'},
{q:'nm hello.o shows "U puts". What does U mean?',o:['puts is unused','puts is defined in this file','puts is needed here but defined somewhere else','puts failed to compile'],a:2,w:'U means undefined in this file. The linker has to find it, in this case in the C library.'},
{q:'What does return 0; at the end of main tell the operating system?',o:['The program printed nothing','The program finished successfully','Free all memory now','Run the program again'],a:1,w:'0 is the success exit status. Any other value usually signals an error.'},
{q:'Why can the compiled code call puts when you wrote printf?',o:['It is a bug in GCC','The compiler may swap in code that behaves the same','printf does not exist in C17','A flag was missing'],a:1,w:'Compilers may change anything as long as the visible behaviour stays the same. This is the as-if rule, and it comes back in Core 6 and Core 12.'},
{q:'An error says "undefined reference to `prnitf`". Which step reported it?',o:['Preprocessing','Compiling','Linking','Running'],a:2,w:'"Undefined reference" always comes from the linker: no object file or library defines that name.'}],
refs:[
{q:'After int& r = a; r = b; what has changed?',o:['r now refers to b','a now holds the value of b','b now holds the value of a','Nothing, because it will not compile'],a:1,w:'A reference cannot be re-pointed, so assigning through r copies b into a.'},
{q:'Which of these can be null?',o:['A pointer','A reference','Both','Neither'],a:0,w:'A pointer can hold nullptr. A reference must be bound to a real object when it is created.'},
{q:'Best parameter type to read a large std::vector<int> without copying it?',o:['std::vector<int>','std::vector<int>*','const std::vector<int>&','std::vector<int>&&'],a:2,w:'A const reference avoids the copy, cannot be null and stops the function from changing the caller\'s vector.'},
{q:'What does the program in the stepper print?',o:['20 100','100 100','20 20','15 100'],a:1,w:'r = bonus copied 100 into score, and p points at bonus, which is also 100.'}],
mem:[
{q:'Where does int counter = 0; written outside any function live?',o:['The stack','The heap','.bss','.text'],a:2,w:'Globals that start at zero go in .bss.'},
{q:'In int *nums = malloc(16); inside main, where is nums itself?',o:['The heap','The stack','.data','.rodata'],a:1,w:"nums is a local variable, so it sits in main's stack frame. Only the block it points to is on the heap."},
{q:"What happens to square's variable result after square returns?",o:['It stays until main returns','Its frame is popped and the memory may be reused','It moves to the heap','free releases it'],a:1,w:'Returning pops the frame. The next call can reuse that exact memory.'},
{q:'Which problem cannot happen with stack memory?',o:['A leak you forgot to free','A stack overflow','Returning a pointer to a local','Reading a variable before setting it'],a:0,w:'Stack memory is reclaimed automatically when the function returns, so there is nothing to forget to free.'}]};
function quiz(el){
  const qs=el.dataset.json?JSON.parse(el.dataset.json):QUIZ[el.dataset.q];
  const render=()=>{el.innerHTML=qs.map((x,i)=>`<fieldset class="qq" data-i="${i}"><legend>${i+1}. ${esc(x.q)}</legend>${x.o.map((o,j)=>`<button type="button" class="opt" data-j="${j}">${esc(o)}</button>`).join('')}<p class="why" hidden></p></fieldset>`).join('')+`<div class="score" aria-live="polite"></div>`;};
  el.addEventListener('click',e=>{
    if(e.target.closest('.again')){render();return}
    const b=e.target.closest('.opt');if(!b)return;
    const f=b.closest('.qq'),x=qs[+f.dataset.i],j=+b.dataset.j,ok=j===x.a;
    $$('.opt',f).forEach(o=>{o.disabled=true;if(+o.dataset.j===x.a)o.classList.add('ok')});
    if(!ok)b.classList.add('no');
    f.dataset.r=ok?1:0;const w=$('.why',f);w.hidden=false;w.textContent=(ok?'Right. ':'Not quite. ')+x.w;
    const answered=$$('.qq[data-r]',el);
    if(answered.length===qs.length){const n=answered.filter(q=>q.dataset.r==='1').length;$('.score',el).innerHTML=`<span>${n} of ${qs.length} right</span><button type="button" class="again">Try again</button>`}
  });
  render();
}


// copy buttons on code blocks written in Markdown
$$('pre.astro-code').forEach(pre=>{
  const w=document.createElement('div');w.className='cb';pre.before(w);
  const b=document.createElement('button');b.className='copy';b.type='button';b.textContent='Copy';
  w.append(b,pre);
});

// course map drawing, built from the module cards on the page
const svg=$('#route');
const tracks=$$('.track').map(s=>({id:s.id.slice(6),mods:$$('.mod',s).map(m=>[m.id.slice(2),$('h3',m).textContent])}));
function draw(){
  if(!svg)return;
  const W=svg.clientWidth;if(!W||tracks.length<4)return;
  const sm=W<600,H=sm?240:300,pad=24,xs=Math.round(W*(sm?.38:.3)),xb=xs+36,xe=W-pad;
  const yT=Math.round(H*.5),yC=Math.round(H*.17),yK=Math.round(H*.8),r=sm?3.5:6;
  const pts=(mods,x0,x1,y)=>mods.map((m,i)=>[m[0],m[1],x0+(x1-x0)*i/(mods.length-1),y]);
  const lines=[[`M${pad} ${yT}H${xs}`,'l-f'],[`M${xs} ${yT}L${xb} ${yK}H${xe}`,'l-k'],[`M${xs} ${yT}H${xe}`,'l-p'],[`M${xs} ${yT}L${xb} ${yC}H${xe}`,'l-c']];
  const sets=[pts(tracks[0].mods,pad,xs-18,yT),pts(tracks[1].mods,xb+12,xe,yC),pts(tracks[2].mods,xb+12,xe,yT),pts(tracks[3].mods,xb+12,xe,yK)];
  const labels=[[pad,yT+32,'Foundations','f'],[xb+12,yC-18,'C','c'],[xb+12,yT-18,'C++','p'],[xb+12,yK+32,sm?'Core':'Core: how it works underneath','k']];
  svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.style.height=H+'px';
  svg.innerHTML=`<defs><filter id="glow" filterUnits="userSpaceOnUse" x="-20" y="-20" width="${W+40}" height="${H+40}"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>`+
    lines.map(([d,c])=>`<path class="${c}" d="${d}" filter="url(#glow)"/>`).join('')+
    lines.map(([d,c])=>`<path class="flow ${c}" d="${d}"/>`).join('')+
    `<circle class="hub" cx="${xs}" cy="${yT}" r="9" filter="url(#glow)"/>`+
    sets.flatMap((s,i)=>s.map(p=>[...p,'fcpk'[i]])).map(([id,t,x,y,tr])=>`<circle class="dot t-${tr}${done.has(id)?' on':''}" cx="${x.toFixed(1)}" cy="${y}" r="${r}" data-m="${id}"><title>${esc(t)}</title></circle>`).join('')+
    labels.map(([x,y,t,c])=>`<text class="rl ${c}" x="${x}" y="${y}">${esc(t)}</text>`).join('');
}
if(svg){const ro=new ResizeObserver(draw);ro.observe(svg)}

function sync(){
  $$('.done').forEach(b=>{const on=done.has(b.dataset.m);b.setAttribute('aria-pressed',on);b.textContent=on?'Done':'Mark done'});
  $$('.track').forEach(s=>{const ids=$$('.mod',s).map(m=>m.id.slice(2)),n=ids.filter(id=>done.has(id)).length;
    $('.bar i',s).style.width=(100*n/ids.length)+'%';$('.cnt',s).textContent=`${n} of ${ids.length} done`});
  const tot=$('#tot');if(tot)tot.textContent=`${done.size} of ${tot.dataset.total} modules done`;
  draw();
}

// hero: typed terminal, flickering hex dump and card spotlight
const calm=!window.matchMedia||matchMedia('(prefers-reduced-motion: reduce)').matches;
const term=$('#term');
if(term&&!calm){
  const lines=$$('p',term).map(p=>[p.className,p.innerHTML,p.textContent]);
  term.style.minHeight=term.offsetHeight+'px';
  const wait=ms=>new Promise(r=>setTimeout(r,ms));
  const caret=document.createElement('span');caret.className='caret';
  (async()=>{for(;;){
    term.textContent='';
    for(const [cls,html,text] of lines){
      const p=document.createElement('p');p.className=cls;term.append(p);
      if(cls==='cmd'){p.append(caret);await wait(420);
        for(const ch of text){caret.before(ch);await wait(32+Math.random()*55)}
        await wait(260);caret.remove()}
      else{await wait(110);p.innerHTML=html}
    }
    const last=document.createElement('p');last.className='cmd';last.append(caret);term.append(last);
    await wait(7000);
  }})();
}
const hexb=$$('#hex .hb i');
if(hexb.length&&!calm)setInterval(()=>{const i=hexb[Math.floor(Math.random()*hexb.length)];i.classList.add('flash');setTimeout(()=>i.classList.remove('flash'),700)},260);
document.addEventListener('pointermove',e=>{const m=e.target.closest&&e.target.closest('.mod');if(!m)return;const r=m.getBoundingClientRect();
  m.style.setProperty('--mx',(e.clientX-r.left)+'px');m.style.setProperty('--my',(e.clientY-r.top)+'px')},{passive:true});

// light and dark mode switch
const tg=$('#theme'),root=document.documentElement;
const setLabel=()=>{if(tg)tg.setAttribute('aria-label',root.dataset.theme==='light'?'Switch to dark mode':'Switch to light mode')};
setLabel();
if(tg)tg.addEventListener('click',()=>{const t=root.dataset.theme==='light'?'dark':'light';root.dataset.theme=t;
  try{localStorage.setItem('sh-theme',t)}catch(e){}
  const m=$('meta[name=theme-color]');if(m)m.content=t==='light'?'#f6f4ef':'#05060a';setLabel()});

// runnable programs: code is sent to Compiler Explorer (godbolt.org), which compiles and runs it
const CE={c:{id:'cg132',lang:'c',std:'-std=c17'},cpp:{id:'g132',lang:'c++',std:'-std=c++23'}};
function runner(el){
  const blocks=$$('.cb',el);if(!blocks.length)return;
  const codeEl=$('code',blocks[0]),orig=codeEl.textContent,cfg=CE[el.dataset.lang]||CE.c;
  let out=blocks[1];
  if(out){out.classList.add('out');$('.copy',out)?.remove()}
  else{out=document.createElement('div');out.className='cb out';out.innerHTML='<pre><code></code></pre>';blocks[0].after(out)}
  const outCode=$('code',out)||$('pre',out);
  const bar=document.createElement('div');bar.className='run-b';
  bar.innerHTML='<button type="button" class="btn pri rb">Run it</button><button type="button" class="btn eb">Edit</button><button type="button" class="btn xb" hidden>Reset</button><a class="ce" target="_blank" rel="noopener">Open in Compiler Explorer ↗</a><span class="rs" aria-live="polite"></span>';
  blocks[0].after(bar);
  const [rb,eb,xb]=$$('button',bar),st=$('.rs',bar),ce=$('.ce',bar);
  const flags=()=>`${cfg.std} -O2 -Wall -Wextra ${el.dataset.flags||''}${cfg.lang==='c'?' -lm':''}`.trim();
  const src=()=>{const t=codeEl.innerText;return(t&&t.trim()?t:codeEl.textContent).replace(/ /g,' ')};
  const link=()=>{const state={sessions:[{id:1,language:cfg.lang,source:src(),compilers:[{id:cfg.id,options:flags()}],executors:[{compiler:{id:cfg.id,options:flags(),libs:[]},stdin:el.dataset.stdin||''}]}]};
    ce.href='https://godbolt.org/clientstate/'+btoa(unescape(encodeURIComponent(JSON.stringify(state))));};
  ce.addEventListener('mousedown',link);ce.addEventListener('focus',link);link();
  eb.addEventListener('click',()=>{const on=codeEl.isContentEditable;codeEl.contentEditable=on?'false':'plaintext-only';
    if(codeEl.contentEditable!=='plaintext-only'&&!on)codeEl.contentEditable='true';
    eb.textContent=on?'Edit':'Done editing';xb.hidden=false;if(!on)codeEl.focus();el.classList.toggle('editing',!on)});
  codeEl.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();document.execCommand('insertText',false,'    ')}});
  xb.addEventListener('click',()=>{codeEl.textContent=orig;codeEl.contentEditable='false';el.classList.remove('editing');eb.textContent='Edit';xb.hidden=true});
  rb.addEventListener('click',async()=>{
    rb.disabled=true;st.textContent='Compiling and running on Compiler Explorer…';out.classList.remove('err');
    try{
      const r=await fetch(`https://godbolt.org/api/compiler/${cfg.id}/compile`,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
        body:JSON.stringify({source:src(),lang:cfg.lang,allowStoreCodeDebug:false,options:{userArguments:flags(),executeParameters:{args:[],stdin:el.dataset.stdin||''},compilerOptions:{executorRequest:true},filters:{execute:true},tools:[],libraries:[]}})});
      if(!r.ok)throw new Error('HTTP '+r.status);
      const j=await r.json(),t=a=>(a||[]).map(x=>x.text).join('\n').replace(/\x1b\[[0-9;]*[A-Za-z]/g,'').replace(/<source>/g,'example.c');
      const build=j.buildResult||{},bErr=t(build.stderr);
      let text='';
      if(j.didExecute===false||(build.code&&build.code!==0)){text=bErr||t(j.stderr)||'The program did not build.';out.classList.add('err');st.textContent='It did not compile. The messages are below.'}
      else{text=t(j.stdout);const e=t(j.stderr);if(e)text+=(text?'\n':'')+e;if(bErr)text=bErr+'\n'+text;
        st.textContent=`Exit code ${j.code}`+(j.code?' (not 0, so the program reported an error or crashed)':'')+'.';if(j.code)out.classList.add('err')}
      text=text.replace(/\x1b\[[0-9;]*m/g,'').replace(/\/app\//g,'').replace(/\nShadow bytes around the buggy address:[\s\S]*?(?=\n==\d+==ABORTING|$)/,'\n(shadow byte map trimmed)');
      outCode.textContent=text||'(no output)';out.dataset.live='1';
    }catch(e){st.textContent='Compiler Explorer could not be reached just now. The output shown is from our own run.'}
    rb.disabled=false;
  });
}
$$('.run').forEach(runner);
$$('.pipe').forEach(pipe);$$('.stepper').forEach(stepper);$$('.mmap').forEach(memmap);$$('.quiz').forEach(quiz);

document.addEventListener('click',e=>{
  const d=e.target.closest('.done');
  if(d){const id=d.dataset.m;done.has(id)?done.delete(id):done.add(id);store.set('sh-done',[...done]);sync();return}
  const c=e.target.closest('.copy');
  if(c){const pre=c.parentElement.querySelector('pre'),raw=pre.textContent,lang=pre.dataset.lang||pre.dataset.language;
    const txt=['sh','console'].includes(lang)?raw.split('\n').filter(l=>l.startsWith('$ ')).map(l=>l.slice(2)).join('\n'):raw;
    const say=t=>{c.textContent=t;setTimeout(()=>{c.textContent='Copy'},1600)};
    try{navigator.clipboard.writeText(txt).then(()=>say('Copied'),()=>say('Select and copy'))}catch(err){say('Select and copy')}
    return}
  const dot=e.target.closest('.dot');
  if(dot){const m=document.getElementById('m-'+dot.dataset.m);if(m)m.scrollIntoView({block:'center'})}
});
sync();
}
