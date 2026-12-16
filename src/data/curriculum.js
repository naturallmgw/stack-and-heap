// The full course: four tracks of modules.
// Each module: [id, title, level, topics, what students build, lesson slug or null, take after]
// Add a lesson by writing src/pages/lessons/<slug>.mdx and putting <slug> in the sixth field.
export const LEVELS={b:'Beginner',i:'Intermediate',a:'Advanced',x:'Internals'};
export const T=[
{id:'f',name:'Foundations',cls:'tr-f',blurb:'Shared by both languages: types, control flow, functions, pointers and the tools you use every day. Taught in C, with notes where C++ differs.',mods:[
['f1','How a program gets built and run','b','Installing GCC, Clang or MSVC; editor and terminal; source, compiler, linker, executable; warnings as your friend','Build Hello, World with two compilers and compare','c-hello'],
['f2','Types and variables','b','int, char, float, double, bool; signed and unsigned; sizeof; ranges in limits.h; literals; implicit conversions and integer promotion','A program that prints the size and range of every built-in type on your machine','types-and-variables'],
['f3','Operators and expressions','b','Arithmetic, integer division and %, comparisons, logical operators and short-circuiting, bitwise operators and shifts, precedence, order of evaluation','A file-permission tool using bit masks','operators-and-expressions'],
['f4','Control flow','b','if and else, switch and fall-through, while, do-while, for, break and continue, nested loops, when goto is acceptable','A number-guessing game with a play-again loop','control-flow'],
['f5','Functions and scope','b','Declarations vs definitions, pass by value, return values, block scope, static and automatic storage, recursion, header files','A small math library split into .h and .c files','functions-and-scope'],
['f6','Arrays and C strings','b','Fixed arrays, indexing and bounds, multidimensional arrays, null-terminated strings, char arrays vs string literals','A word and line counter like wc','arrays-and-strings'],
['f7','Pointers','b','Addresses, & and *, pointer arithmetic, arrays decaying to pointers, NULL and nullptr, pointers to pointers, const with pointers','Reverse, rotate and search an array using only pointers','pointers'],
['f8','Input, output and files','b','printf and scanf formats, reading lines safely, fopen, fread and fwrite, checking for errors; a first look at iostream in C++','A CSV reader that prints column averages','input-output-and-files'],
['f9','Debugging and tooling','b','gdb and lldb, breakpoints and watchpoints, -Wall -Wextra -Werror, AddressSanitizer and UBSan, Valgrind, reading compiler errors','Find and fix five planted bugs in a broken program','debugging-and-tooling']]},
{id:'c',name:'C',cls:'tr-c',blurb:'Manual memory, the preprocessor, linking, data structures, systems programming, concurrency, embedded work and modern C up to C23.',mods:[
['c1','Dynamic memory','i','malloc, calloc, realloc, free; who owns what; leaks, double free and use after free; checking for NULL','A growable array (your own vector) in C','dynamic-memory','Foundations 9'],
['c2','Structs, unions and enums','i','Struct layout, padding and alignment, offsetof, designated initialisers, bit-fields, typedef, tagged unions','A parser for a binary packet header','structs-unions-and-enums'],
['c3','Strings done safely','i','string.h, snprintf, strtol and friends, buffer overflows and how to avoid them, UTF-8 basics','A safe string builder library','strings-done-safely'],
['c4','The preprocessor','i','#include, object-like and function-like macros and their traps, include guards, conditional compilation, X-macros, _Generic','A debug logging macro that adds file and line numbers','the-preprocessor'],
['c5','Multi-file programs and build tools','i','Translation units, extern and static linkage, headers done right, Make and CMake, static and shared libraries','A library plus an app that uses it, built with CMake','multi-file-programs'],
['c6','Function pointers and callbacks','i','Function pointer syntax, qsort with comparators, dispatch tables, simple plugin interfaces','A command-line calculator driven by a dispatch table','function-pointers'],
['c7','Data structures in C','i','Linked lists, stacks, queues, hash tables, binary search trees, heaps, intrusive containers','A hash map with its own test suite','data-structures-in-c'],
['c8','Errors and robust code','i','Return codes, errno, the goto cleanup pattern, assert, designing APIs that are hard to misuse','Harden the CSV reader against bad input','errors-and-robust-code'],
['c9','Tour of the C standard library','i','stdio, stdlib, math, time, ctype, stdint and inttypes, stdbool, setjmp and longjmp, threads.h','A command-line to-do app using only the standard library','c-standard-library'],
['c10','Systems programming with POSIX','a','Processes, fork and exec, file descriptors, pipes, signals, sockets, mmap','A tiny shell, then a TCP echo server','posix-systems-programming'],
['c11','Concurrency in C','a','pthreads and C11 threads, mutexes, condition variables, C11 atomics, data races and how to find them','A thread pool that runs jobs from a queue','concurrency-in-c'],
['c12','Modern C, C99 to C23','a','Variable-length arrays, compound literals, static assertions, and from C23: nullptr, constexpr, typeof, the bool keyword, attributes, #embed','Upgrade an old C89 program to C23','modern-c'],
['c13','Embedded and bare-metal C','a','volatile, memory-mapped registers, bit manipulation, interrupts, life without a heap, startup code and linker scripts','Blink an LED and read a button on a microcontroller or simulator','embedded-c'],
['c14','C capstone','a','Design, testing, profiling and documentation on one real program','Pick one: a memory allocator, a small interpreter or an HTTP server','c-capstone']]},
{id:'p',name:'C++',cls:'tr-p',blurb:'Classes, RAII, templates, the standard library, move semantics, concurrency and modern C++ through C++23.',mods:[
['p1','From C to C++','i','Namespaces, iostream, std::string, references, overloading, default arguments, auto, range-for, nullptr','Rewrite the word counter in idiomatic C++','cpp-refs','Foundations 7'],
['p2','Classes and objects','i','Members and access, constructors and destructors, initialiser lists, this, const member functions, static members, friends','A bank account class that enforces its own rules','classes-and-objects'],
['p3','RAII and smart pointers','i','Destructors as cleanup; the rules of zero, three and five; unique_ptr, shared_ptr, weak_ptr; make_unique','An RAII wrapper for a C file handle','raii-and-smart-pointers'],
['p4','Operator overloading and value types','i','Arithmetic and comparison operators, the <=> spaceship operator, stream operators, conversions and explicit','A Fraction class that behaves like a built-in number','operator-overloading'],
['p5','Inheritance and polymorphism','i','virtual functions, override and final, abstract classes, virtual destructors, object slicing, multiple inheritance','A game entity system with a base class and three kinds of entity','inheritance-and-polymorphism'],
['p6','Templates, part 1','i','Function and class templates, type deduction, specialisation, non-type template parameters','A generic fixed-size ring buffer','templates-part-1'],
['p7','Containers and algorithms','i','vector, array, deque, list, map, unordered_map, set; iterators and invalidation; algorithms; lambdas; std::function','A word-frequency report using only standard containers','containers-and-algorithms'],
['p8','Errors and exceptions','a','throw and catch, stack unwinding, noexcept, exception-safety guarantees, std::optional, std::expected (C++23)','A config-file loader that reports errors three different ways','exceptions'],
['p9','Move semantics','a','Value categories, rvalue references, std::move, perfect forwarding with std::forward, copy elision and return value optimisation','Add move support to your own string class and measure the speed-up','move-semantics'],
['p10','Templates, part 2: generic code','a','Variadic templates, fold expressions, type traits, SFINAE, if constexpr, concepts and requires (C++20), CRTP','A type-safe formatting function','generic-programming'],
['p11','Compile-time programming','a','constexpr, consteval, constinit, compile-time tables, template metaprogramming','A lookup table computed entirely at compile time','compile-time-programming'],
['p12','Modern C++: 17, 20 and 23','a','Structured bindings, string_view, span, variant, ranges and views, coroutines, modules, std::format and std::print, deducing this','Rebuild the word-frequency report with ranges and std::print','modern-cpp'],
['p13','Concurrency in C++','a','std::thread and jthread, mutexes and scoped_lock, condition variables, atomics and memory order, futures, parallel algorithms','A concurrent job queue with clean shutdown','concurrency-in-cpp'],
['p14','Design, testing and tooling','a','Value semantics, pimpl, type erasure, common patterns, API and ABI stability, GoogleTest or Catch2, CMake, vcpkg and Conan','Package your library with tests and continuous integration','design-and-testing'],
['p15','Performance','a','Profiling with perf or VTune, cache-friendly data layout, data-oriented design, avoiding allocations, small buffer optimisation, benchmarking','Speed up a particle simulation and prove it with benchmarks','performance'],
['p16','C++ capstone','a','Putting everything together on one real project','Pick one: a small game engine loop, a ray tracer or a key-value store','cpp-capstone']]},
{id:'k',name:'Core: how it works underneath',cls:'tr-k',blurb:'Runs alongside both lines. Compilation, linking, memory layout, calling conventions, undefined behaviour, the C++ object model and the memory model. Each module says what to finish first.',mods:[
['k1','The compilation pipeline','x','Preprocessing, compiling, assembling, linking and loading; gcc -E, -S and -c; nm and objdump','Trace one program through every stage and explain each output','compilation-pipeline','Foundations 1'],
['k2','Object files and linking','x','ELF, PE and Mach-O; symbols and relocations; static vs dynamic linking; PLT and GOT; name mangling; extern "C"; the one-definition rule','Build one library statically and dynamically and compare the binaries',null,'C 5'],
['k3','Memory layout of a running program','x','text, rodata, data, bss, heap, stack and mappings; virtual memory and pages; ASLR','Map your own process with /proc/self/maps','core-memory','Foundations 7'],
['k4','The stack and calling conventions','x','Stack frames, registers, System V and Windows x64 calling conventions, prologue and epilogue, stack overflow, tail calls','Walk a stack by hand in gdb',null,'Core 3'],
['k5','How malloc works','x','Free lists, bins, arenas, fragmentation, brk and mmap, allocator trade-offs','Write an arena allocator and a free-list allocator',null,'C 1'],
['k6','Undefined behaviour','x','Undefined, unspecified and implementation-defined behaviour; strict aliasing; signed overflow; the as-if rule; how optimisers use UB; sanitizers','Find the UB in ten short programs, then prove it with UBSan',null,'Foundations 9'],
['k7','Reading assembly','x','x86-64 and ARM64 basics, Compiler Explorer, how loops, switch and calls compile, optimisation levels compared','Explain the assembly of five of your own functions',null,'Core 4'],
['k8','The C++ object model','x','Object layout and padding, empty base optimisation, vtables and the vptr, how virtual calls dispatch, RTTI and dynamic_cast, multiple inheritance and thunks','Draw a class hierarchy in memory and check it in a debugger',null,'C++ 5'],
['k9','Lifetimes and exceptions underneath','x','Static initialisation order, global constructors, zero-cost exceptions and unwind tables, what destructors compile to','Trace an exception from throw to catch in a debugger',null,'C++ 8'],
['k10','Templates and the library underneath','x','Instantiation, two-phase lookup, argument-dependent lookup, code bloat, how vector grows, small string optimisation, why iterators get invalidated','Write a minimal vector that grows like std::vector',null,'C++ 9'],
['k11','The memory model','x','Caches and cache lines, false sharing, atomics, memory orders, happens-before, lock-free basics','A lock-free single-producer, single-consumer queue',null,'C++ 13'],
['k12','Optimisation and the compiler','x','What -O2 and -O3 do, inlining, link-time and profile-guided optimisation, vectorisation, restrict and aliasing','Get the compiler to vectorise a loop and show it in the assembly',null,'Core 7'],
['k13','Inside the toolchain','x','How a compiler is built (front end, IR, back end, LLVM), debug info and DWARF, build systems and caching','A tiny compiler for arithmetic expressions that emits assembly',null,'Core 12']]}
];

export const ALL=T.flatMap(t=>t.mods);
