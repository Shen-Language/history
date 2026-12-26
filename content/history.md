<!-- The story at the top of the page. README.md explains the format. -->

In 1990 Mark Tarver had an idea about type checking. Following it through took three languages and more than thirty years.

## SEQUEL

1989 to 1994

### 1989: A tool for writing Lisp faster

Mark Tarver is a research assistant at Edinburgh’s Laboratory for Foundations of Computer Science, working in Lisp. To save himself time he writes a 700-line program that turns functions defined by pattern matching into reasonably efficient Lisp.[^account]

### 1990: Type checking is deduction

Cycling in the Lake District that spring, he sees that a language’s type system could be written down as rules of logic, and that those rules could be compiled into a fast type checker. Researchers in type theory could then read the type system, experiment with it and extend it.[^account]

```code An illustration, not a historical document: the standard rule for applying a function, in Shen’s notation
F : (A --> B);  X : A;
______________________
(F X) : B;
```

It takes another fifteen years to make the idea work completely.[^account]

### 1992: SEQUEL is introduced

The first version of the idea is SEQUEL, the SEQUEnt processing Language. It carries type rules for more than 300 Common Lisp functions, and it also lets people build theorem provers by typing in the rules of a logic.[^account] The paper, [“A Language for Implementing Arbitrary Logics”](https://ijcai.org/proceedings/1993/115), appears at IJCAI in 1993.

### 1994: A theorem prover in 6,000 lines

Andrew Adams rebuilds the Boyer-Moore theorem prover in SEQUEL for his master’s project. His 6,000 lines generate nearly 30,000 lines of Common Lisp, and take several minutes to load and check on the workstations of the day.[^account]

SEQUEL 7.0, dated February 1994, survives in the [CMU AI Repository](https://www.cs.cmu.edu/Groups/AI/lang/lisp/code/tools/sequel/0.html).

## Qi

1998 to 2009

### 1998: Moving away from Lisp

SEQUEL was slow, tied to Common Lisp’s habits, and had no formal semantics. Tarver starts taking things out. Dropping overloading alone removes 10,000 lines of code.[^account]

### 1999: A theory, and a name

Over two years the language gains a formal type theory and a semantics. It is rewritten twice, and becomes consistent with the lambda calculus. Tarver, a Taoist, names it Qi, after the life force.[^account]

### 2003: Seven times faster

A new algorithm, T*, makes type checking seven times faster, and a proof of its correctness follows. Qi wins Tarver a Promising Inventor Award from the State University of New York.[^account]

### 2005: Qi goes public

Qi 6.1 is released in April, along with a web edition of the book *Functional Programming in Qi*. A new way of compiling Prolog has made the type checker four times faster again. Hardware aside, Qi checks programs nearly thirty times faster than SEQUEL did.[^account]

```chart Lines of code[^account]
SEQUEL, 1993 | over 23,000
Qi 6.1, 2005 | 6,500
```

### 2007: Faster, and on more Lisps

Four releases, from Qi 7.2 to 9.0, take Qi beyond CLisp to CMU Common Lisp,[^qi72] SBCL and Allegro.[^qi80] Yaroslav Kavenchuk contributes significantly to the SBCL port.[^qi73]

After arguments on the Lisp newsgroup about the speed of Lisp, Qi 9.0 adds a turbo mode that avoids repeating tests shared by overlapping patterns.[^qi90]

### 2008: Qi II

In November the language is released as Qi II, rewritten from the ground up, with lazy evaluation and a compiler that uses type information. A second edition of the book documents it.[^qi2] Updates follow into 2009.[^qi103]

## Shen

2009 to today

### 2009: How little does a language need?

Speaking at the European Lisp conference in Milan, Tarver proposes a language like Qi resting on so few instructions that it could be moved to almost any platform.[^account]

```chart Built-in functions needed[^account]
Common Lisp offers | over 700
Qi used | 118
Shen, 2011 | 43
```

### 2011: Shen

A public appeal in 2010 pays for the work. Shen appears in September 2011,[^shen17] running on 43 instructions known as KLambda. It is named for the highest form of energy in Taoism, and the Chinese word for spirit.[^account]

### 2011: The 2011 Committee

A month before the release, Tarver introduces a committee to advise on the language, and to take over its copyright should he die or be unable to go on. He chairs it, with [Vasil Diadov](https://github.com/vasil-sd) as vice-chairman, Kian Wilcox, Carl Shapiro and Willi Riha.[^committee]

People who port Shen to a new platform, or contribute in other ways, are offered a seat.[^tradition] [Ramil Farkhshatov](https://github.com/gravicappa) and [Bruno Deferrari](https://github.com/tizoc) join in February 2012,[^seat1] [Håkan Råberg](https://github.com/hraberg) in April,[^seat2] Joel Shellman in November,[^seat3] [Greg Spurrier](https://github.com/gregspurrier) in 2013,[^seat4] [Mark Thom](https://github.com/mthom) in 2015,[^tradition] [Aditya Siram](https://github.com/deech) in 2016,[^seat5] [Tatsuya Tsuda](https://github.com/otabat) in 2017,[^seat6] and [Chris Double](https://github.com/doublec) and Neal Alexander in 2021.[^seat7] That December Deferrari becomes vice-chairman.[^vice] Several earlier members are now emeritus.[^members]

### 2011–13: One language, many platforms

The small core does its job. Within eighteen months of its release, Shen runs on Common Lisp, Scheme, Clojure, JavaScript, Java, Python and Ruby.[^account]

Much of this is other people’s work. Before Shen is even released, Kian Wilcox starts the port to SBCL, and [Vasil Diadov](https://github.com/vasil-sd) has an experimental one running on Gambit Scheme.[^sbcl2011][^gambit2] [Ramil Farkhshatov](https://github.com/gravicappa) brings Shen to JavaScript[^js] and Python,[^python] [Håkan Råberg](https://github.com/hraberg) to Clojure[^clojure] and then to Java,[^java] [Bruno Deferrari](https://github.com/tizoc) to Chibi Scheme,[^chibi] and [Greg Spurrier](https://github.com/gregspurrier) to Ruby.[^ruby] In May 2013 [Matthieu Lagacherie](https://github.com/lmatthieu) announces a second port to Python,[^pyshen] and [wehu](https://github.com/wehu) publishes one in C++.[^cpp]

### 2012–14: Two books

*The Book of Shen* goes out to its first readers in November 2012.[^tbos1] A fuller second edition, in January 2014, becomes the standard for the language.[^canon] The fifth appears in 2025.[^tbos5]

*Logic, Proof and Computation* follows in December 2014.[^lpc2] It teaches logic from the beginning, with Shen programs to check the reader’s proofs.[^lpcintro] Tarver wrote the first version within a month, on a journey to China in the early 2000s.[^lpc1]

### 2014–18: A second wave

[Mark Thom](https://github.com/mthom) writes Shentong, a port to Haskell.[^haskell] [Robert Koeninger](https://github.com/rkoeninger) brings Shen to .NET[^clr] and again to JavaScript,[^shenscript] and [Aditya Siram](https://github.com/deech) to Emacs Lisp.[^elisp]

In 2017 come C[^c] and another port to the Java virtual machine from [Tatsuya Tsuda](https://github.com/otabat),[^jvm] Wasp Lisp from [Chris Double](https://github.com/doublec),[^wasp] Go from [Arthur Mao](https://github.com/tiancaiamao)[^go] and GraalVM from [Ragnar Dahlén](https://github.com/ragnard).[^truffle] [Sebastian Borrazas](https://github.com/sborrazas) follows with Erlang in 2018.[^erlang]

In April 2017 Koeninger sets up a repository for the SBCL port.[^sbcl] Within days Deferrari publishes it under the Shen-Language organization and updates it to Shen 20,[^sbclorg] and in May Koeninger merges it with the CLisp one into a single Common Lisp port.[^unified]

### 2015: Open source

Shen 17 moves to the BSD license in February.[^bsd]

### 2015: Shen Professional

In August Tarver reopens Lambda Associates to build Shen Professional, a commercial, closed-source version of the language.[^lambda] The first downloads go out at the end of September.[^sp1]

It is where Tarver’s work on Shen continues for the next few years. Version 28, in January 2021, already separates a symbol from the function it names.[^sp28]

### 2016: The kernel passes to the community

By now Tarver has stopped maintaining the open-source kernel, whose last release was in May 2015.[^stopped] In October Siram proposes developing it on GitHub,[^proposal] where Deferrari has kept a mirror of it.[^mirror] The mirror becomes the working repository. Deferrari releases Shen 19.3 from it in February 2017[^k193] and Shen 20 in April,[^k20] with contributions from Koeninger and others.[^contributors]

### 2018: A sleepless summer

During a hot summer’s insomnia, Tarver writes a version of Shen’s parser generator whose output can itself be type checked. He describes it as the start of a new chapter.[^account]

### 2019: Two ports, one compiler

In October Deferrari replaces the compiler of the Common Lisp port with an adapted version of the one in Shen/Scheme, so that its code runs faster and uses less memory.[^newcl] That compiler is itself written in Shen, and dates from 2017, when Deferrari moved Shen/Scheme to Chez Scheme.[^chez]

### 2021: Every line rewritten

After working on it privately from 2019, Tarver releases a new kernel with every line rewritten: a new Prolog that can run for hours in limited memory, and a clean separation between a symbol and the function it names. It begins the S series, which modern Shen runs on.[^account]

### 2022: The community kernel joins the S series

In March Deferrari releases version 32 of the community kernel, the first full release based on Tarver’s new one.[^k32] Deferrari still maintains it, bringing in Tarver’s new S kernels for the ports to build on.[^kernels]

### 2023–24: Back to logic

Tools for logic that began in Shen Professional[^ftp] become open source. In March 2023 comes THORN, a theorem prover for first-order logic in 588 lines of Shen.[^thorn] In June comes the Logic Lab, for building proof systems for logics of one’s own, with a book about it.[^lab] A third edition of *Logic, Proof and Computation* has its programs largely rebuilt with the Logic Lab.[^lpc3]

In September 2023 Tarver releases Yggdrasil,[^ygg] an idea from ten years before. It turns a Shen program into one that runs on its own in another language.[^yggpage] Shen/tk, for writing graphical programs, follows in June 2024.[^tk]

### 2026: Old ports, new ports

By now many ports no longer build, or have fallen behind the kernel. In September Tarver announces a revival. Working with ChatGPT, he brings three of them up to the S series: Python, Java and JavaScript.[^revival] The JavaScript one, first written by Farkhshatov in 2012, becomes Shen online.[^online]

Others pick up old ports too. [Pierre Rouleau](https://github.com/pierre-rouleau) continues the one for Emacs Lisp,[^elisp2] and [Reuben Brooks](https://github.com/pyrex41) those for C,[^c2] Go[^newports] and GraalVM.[^truffle2] Brooks and Deferrari bring the community’s Common Lisp port from Shen 22 to the S series.[^cl41][^cl43] Brooks also writes new ports, for Rust, LuaJIT,[^newports] Julia,[^julia] Swift[^swift] and WebAssembly,[^wasm] and Deferrari writes Shen/JIT, which compiles Shen to native code.[^jit]

### 2026: Forty years of THORN

In November Tarver announces THORN 22, which he expects to be the last. It makes 40 million inferences a second. The first theorem prover he wrote, as a novice Lisp programmer forty years earlier, made ten. It was called THORN too.[^thorn22]

<!-- Sources, numbered on the page in the order the story cites them. -->

[^account]: Mark Tarver, [The history of Shen condensed in a few pages](https://groups.google.com/g/qilang/c/mizEPRFRbIM/m/pf0n_sYEAgAJ), 22 December 2025
[^qi72]: Lambda Associates, [What’s new in 7.2](https://web.archive.org/web/20071027163922/http://www.lambdassociates.org/Download/whatsnew.htm), 2007, in the Internet Archive
[^qi73]: Mark Tarver, [Qi 7.3 for SBCL is available](https://groups.google.com/g/qilang/c/jRVr7Agns40/m/ZQDloiEhuBMJ), 9 May 2007
[^qi80]: Mark Tarver, [Qi 8.0 for Allegro](https://groups.google.com/g/qilang/c/tyfFOi5MW4U), 23 May 2007
[^qi90]: Mark Tarver, [Qi 9.0 Turbo-E](https://groups.google.com/g/qilang/c/12u1BJ7bP-8/m/FG18eLVxLRsJ), 15 July 2007
[^qi2]: Mark Tarver, [Qi II is released](https://groups.google.com/g/qilang/c/GFaFXqElI9U/m/Bukq9ppZFycJ), 27 November 2008
[^qi103]: Mark Tarver, [Qi 1.03 available](https://groups.google.com/g/qilang/c/SeknM-ZxCxk/m/xmjkkriBIC4J), 6 January 2009
[^shen17]: Mark Tarver, [Shen 1.7 to be released](https://groups.google.com/g/qilang/c/ZFMf5oqsymg/m/W5HEMd_W5TkJ), 22 September 2011
[^sbcl2011]: Mark Tarver, [Shen runs under SBCL](https://groups.google.com/g/qilang/c/CbtoZqrC_RE/m/BCEg-alnL2cJ), 22 August 2011
[^gambit2]: Mark Tarver, [set and lambda](https://groups.google.com/g/qilang/c/UK2JGfDl3X8/m/7s0eNf2THCwJ), 17 March 2012
[^js]: Ramil Farkhshatov, [Shen-js](https://groups.google.com/g/qilang/c/jPhG0YmuJjs/m/bYtau_wHlsIJ), 26 January 2012
[^python]: Ramil Farkhshatov, [Shen-py](https://groups.google.com/g/qilang/c/RclCynh8_hA/m/cgUKmtna7HMJ), 29 April 2013; [first commit](https://github.com/gravicappa/shen-py) 18 February 2013
[^clojure]: Håkan Råberg, [Porting Shen to Clojure](https://groups.google.com/g/qilang/c/JWiTlxOh66E/m/GrIkQNLy4IgJ), 12 March 2012
[^java]: Håkan Råberg, [Shen Java (using JDK 8)](https://groups.google.com/g/qilang/c/oo70ZqJTiAI/m/b8txbNziHEAJ), 13 June 2013; [first commit](https://github.com/hraberg/Shen.java) 16 September 2012
[^chibi]: Bruno Deferrari, [chibi-scheme port of Shen on Github](https://groups.google.com/g/qilang/c/oBmbnKvA-0s/m/DCVE27w_Pf8J), 18 July 2012
[^ruby]: Greg Spurrier, [ShenRuby 0.1.0](https://groups.google.com/g/qilang/c/IEBOpXgwqgM), 31 December 2012, quoted in the reply
[^pyshen]: Matthieu Lagacherie, [First release of PyShen](https://groups.google.com/g/qilang/c/O6uZijrfC3s), 14 May 2013, quoted in the reply
[^cpp]: Artella Coding, [Anybody interested in a C++ port?](https://groups.google.com/g/qilang/c/1u7IXR1kabY/m/yULtiOcswOMJ), 8 September 2013; [first commit](https://github.com/wehu/ShenCPP) 31 May 2013
[^haskell]: Mark Thom, [Haskell port of Shen](https://groups.google.com/g/qilang/c/fnez279TQCw/m/ZMI5GFn-vvQJ), 11 December 2014
[^clr]: Robert Koeninger, [Shen for CLR passing standard test suite](https://groups.google.com/g/qilang/c/PpVKzRzgFk4/m/m7B25Z4GFwAJ), 22 January 2017; [first commit](https://github.com/rkoeninger/ShenSharp) 18 June 2015
[^shenscript]: Robert Koeninger, [ShenScript](https://github.com/rkoeninger/ShenScript), first commit 29 October 2017
[^elisp]: Aditya Siram, [Shen Elisp](https://groups.google.com/g/qilang/c/l0xeGT7xD5s), 30 April 2016
[^c]: Tatsuya Tsuda, [Shen-C](https://groups.google.com/g/qilang/c/lHXfxEYFmGs/m/eQwdmftiAgAJ), 18 April 2017
[^jvm]: Tatsuya Tsuda, [Shen-JVM](https://groups.google.com/g/qilang/c/tZM1FbEJABc/m/mIVQP-1gCgAJ), 4 November 2017
[^wasp]: Chris Double, [Wasp Lisp port of Shen](https://groups.google.com/g/qilang/c/cbMl5bIGUiE/m/MF2PqIIIBAAJ), 23 April 2017
[^go]: Arthur Mao, [Shen-Go](https://groups.google.com/g/qilang/c/aYxQC0JrHVA/m/vbdWgcYVBgAJ), 3 December 2017
[^truffle]: Ragnar Dahlén, [shen-truffle](https://groups.google.com/g/qilang/c/41SFMSkUg0Q/m/oxZlo-BWCAAJ), 16 August 2017
[^erlang]: Sebastian Borrazas, [Erlang Port](https://groups.google.com/g/qilang/c/DX_udwQ_5zo/m/jlyeHzOoAQAJ), 7 October 2018
[^sbcl]: Robert Koeninger, [Getting standard ports under source control](https://groups.google.com/g/qilang/c/5sS2D6v-AXM/m/RB7xQsL6DAAJ), 4 April 2017
[^sbclorg]: Bruno Deferrari, [reply in the same thread](https://groups.google.com/g/qilang/c/5sS2D6v-AXM/m/tTcUC6YmDgAJ), 8 April 2017
[^unified]: Robert Koeninger, [Unified code base for Shen on Common Lisp](https://groups.google.com/g/qilang/c/JsW6pr_f3fU/m/Y7I65f5vAAAJ), 6 May 2017
[^bsd]: Mark Tarver, [Shen has transitioned to BSD](https://groups.google.com/g/qilang/c/pt1nmdcOOVU), 3 February 2015
[^newcl]: Bruno Deferrari, [New Shen/CL releases](https://groups.google.com/g/qilang/c/OKbjtQds2m8/m/AhBmyHQACQAJ), 13 October 2019; [changelog](https://github.com/Shen-Language/shen-cl/blob/master/CHANGELOG.md) of version 3.0.0
[^chez]: Bruno Deferrari, [Chez Scheme support](https://groups.google.com/g/qilang/c/5aa2py8phO0/m/l4ipA1prCAAJ), 20 May 2017
[^revival]: Mark Tarver, [S series revival program](https://groups.google.com/g/qilang/c/dhTdKV70XMc/m/L-sbXufQBQAJ), 16 September 2026
[^online]: Mark Tarver, [Shen online](https://groups.google.com/g/qilang/c/O1p-SqtG2HQ/m/ZtN2qAK4AgAJ), 10 October 2026
[^elisp2]: Pierre Rouleau, [Shen 43.9 port for Emacs Lisp](https://groups.google.com/g/qilang/c/lBeQdwKJmuU/m/HavV3C6YAQAJ), 24 December 2026
[^c2]: Reuben Brooks, [link to the C port](https://groups.google.com/g/qilang/c/AjSH7Gjp4bU/m/0JUzT9ZVBgAJ), 18 September 2026
[^newports]: Reuben Brooks, [New Shen Ports](https://groups.google.com/g/qilang/c/lpi3n3lyJMA/m/EXibhpHJCwAJ), 10 June 2026
[^truffle2]: Reuben Brooks, [update of shen-truffle](https://groups.google.com/g/qilang/c/B-7pSOa5Ffs/m/O3T4niLmBAAJ), 19 August 2026
[^cl41]: Reuben Brooks, [update of shen-cl to kernel 41.1](https://groups.google.com/g/qilang/c/B-7pSOa5Ffs/m/9jLE1qHJCwAJ), 10 June 2026
[^cl43]: Bruno Deferrari, [Shen/CL 3.2.0](https://github.com/Shen-Language/shen-cl/releases/tag/v3.2.0), 16 October 2026
[^julia]: Reuben Brooks, [announcement of shen-julia](https://groups.google.com/g/qilang/c/FBUgVWwRnFQ/m/KfpjVshTAgAJ), 24 June 2026
[^swift]: Reuben Brooks, [shen-swift](https://github.com/pyrex41/shen-swift), first commit 20 June 2026
[^wasm]: Reuben Brooks, [shen-wasm](https://groups.google.com/g/qilang/c/yZa3c99z764/m/8D0v1r8sBwAJ), 8 December 2026
[^jit]: Bruno Deferrari, [Shen/JIT](https://groups.google.com/g/qilang/c/5KKZ3Y2GVSI/m/Cw4CCp3WAAAJ), 5 November 2026
[^committee]: Mark Tarver, [2011 Committee](https://groups.google.com/g/qilang/c/V8Jw-EdhDFA/m/x7m4qFqptWwJ), 20 August 2011
[^tradition]: Mark Tarver, [Mark Thom is newest 2011 committee member](https://groups.google.com/g/qilang/c/pXTwH1zWxoE/m/i-pIl7gLZpQJ), 2 April 2015
[^stopped]: Mark Tarver, [Github, The Web Site & Suggestions](https://groups.google.com/g/qilang/c/xm4moizjI_4/m/5gtLTKntBgAJ), 2 October 2016
[^proposal]: Aditya Siram, [Github, The Web Site & Suggestions](https://groups.google.com/g/qilang/c/xm4moizjI_4/m/4cuNKWXjBgAJ), 2 October 2016
[^mirror]: Mark Tarver, [reply in the same thread](https://groups.google.com/g/qilang/c/xm4moizjI_4/m/l_LUZoDmBgAJ), 2 October 2016
[^k193]: Bruno Deferrari, [changelog of the community kernel](https://github.com/Shen-Language/shen-sources/blob/master/CHANGELOG.md#193---2017-02-17), 17 February 2017
[^k20]: Bruno Deferrari, [Shen OS Kernel 20.0 Release](https://groups.google.com/g/qilang/c/x0_TOtfxSrE/m/_rJDk84sBAAJ), 23 April 2017
[^k32]: Bruno Deferrari, [Shen OS Kernel 32.0](https://github.com/Shen-Language/shen-sources/releases/tag/shen-32), 6 March 2022
[^kernels]: [Releases of the community kernel](https://github.com/Shen-Language/shen-sources/releases)
[^contributors]: [Contributors to the community kernel](https://github.com/Shen-Language/shen-sources/graphs/contributors)
[^seat1]: Mark Tarver, [Two new committee members](https://groups.google.com/g/qilang/c/zvD2ejPzSmU/m/muXZk9TKA_oJ), 8 February 2012
[^seat2]: Mark Tarver, [Håkan Råberg becomes latest 2011 committee member](https://groups.google.com/g/qilang/c/Jc_iQ5_-CVI/m/VSWxW2oGfpcJ), 6 April 2012
[^seat3]: Mark Tarver, [Joel Shellman becomes 2011 committee member](https://groups.google.com/g/qilang/c/3YRW2C6Kcng/m/VIeKjPO6jd0J), 8 November 2012
[^seat4]: Mark Tarver, [Greg Spurrier becomes 10th 2011 Committee Member](https://groups.google.com/g/qilang/c/xU2Sj_k631U/m/Fi9VHiHpLlEJ), 20 January 2013
[^seat5]: Mark Tarver, [Deech (Aditya) becomes member of the 2011 committee](https://groups.google.com/g/qilang/c/DuyiDZe_sUg/m/1p0980h3BQAJ), 26 August 2016
[^seat6]: Mark Tarver, [Tatsuya Tsuda newest 2011 committee member](https://groups.google.com/g/qilang/c/Vvas0aXANbA/m/v3_IGaMqAAAJ), 21 June 2017
[^seat7]: Mark Tarver, [Elevation to the 2011 committee; Chris Double and Neal Alexander](https://groups.google.com/g/qilang/c/jmU1d1kX9Sw/m/qQw2XA8OBAAJ), 26 October 2021
[^vice]: Mark Tarver, [Bruno Deferrari becomes vice-chairman of the 2011 committee](https://groups.google.com/g/qilang/c/__ActgFrZ_o/m/arCytkbnCgAJ), 3 December 2021
[^members]: Mark Tarver, [Community](https://shenlanguage.org/community.html), members as of 2021
[^lambda]: Mark Tarver, [Lambda Associates is reformed](https://groups.google.com/g/qilang/c/PCw7d33Tzv8/m/rndQLlhqAwAJ), 30 August 2015
[^sp1]: Mark Tarver, [Shen Professional is green to go](https://groups.google.com/g/qilang/c/7iIBTOtVnmw/m/Vry6ooxFCgAJ), 30 September 2015
[^sp28]: Mark Tarver, [SP 28 and its predecessors - ten years of development](https://groups.google.com/g/qilang/c/RigkdGwzyAU/m/UZo2Kw9MCQAJ), 29 January 2021
[^tbos1]: Mark Tarver, [TBoS is now going out](https://groups.google.com/g/qilang/c/Rg9gMwH-mYM/m/xuds0F88CZsJ), 15 November 2012
[^canon]: Mark Tarver, [Volunteer work to assemble canonical test suite](https://groups.google.com/g/qilang/c/030OiCTi5vs/m/0Za6JScjOB0J), 25 September 2014
[^tbos5]: Mark Tarver, [Book of Shen 5th edition](https://groups.google.com/g/qilang/c/AOk70oovWFs/m/eVA2B88XAgAJ), 22 May 2025
[^lpc2]: Mark Tarver, [“Logic, Proof and Computation” is now available](https://groups.google.com/g/qilang/c/yFqht53ik8Y/m/TVUGkW1THocJ), 1 December 2014
[^lpcintro]: Mark Tarver, [Online course in combined logic coming up](https://groups.google.com/g/qilang/c/_5T3Z4eh3s4/m/VEFC8KcLuNwJ), 29 April 2014
[^lpc1]: Mark Tarver, [Hi, I was just wondering...](https://groups.google.com/g/qilang/c/HxaCVkVycz0/m/gNo-fdakfckJ), 14 February 2009
[^ftp]: Mark Tarver, [The anatomy of a high-performance theorem-prover](https://groups.google.com/g/qilang/c/N5zJ02GBddo/m/GlQ9jE6wBQAJ), 26 September 2016
[^thorn]: Mark Tarver, [Release of FTP under THORN title](https://groups.google.com/g/qilang/c/eJrwqTlNcjA/m/9ZkYpCf4AgAJ), 13 March 2023
[^lab]: Mark Tarver, [Programming the Logic Lab](https://groups.google.com/g/qilang/c/Q5AyWIvQlPg/m/dDYR4CJJAwAJ), 24 June 2023
[^lpc3]: Mark Tarver, [About Logic, Proof and Computation, 3rd edition](https://groups.google.com/g/qilang/c/lbJPdK7XJ4k/m/P6Qx1DE3CgAJ), 29 April 2023
[^ygg]: Mark Tarver, [Yggdrasil 1.0](https://groups.google.com/g/qilang/c/x45f0hW0DCY/m/cwXuNQmRAQAJ), 4 September 2023
[^yggpage]: Mark Tarver, [Yggdrasil](https://shenlanguage.org/yggdrasil.html)
[^tk]: Mark Tarver, [Shen/tk 1.0 is available](https://groups.google.com/g/qilang/c/ihosaApGdOg/m/kkm-ix1ZDwAJ), 4 June 2024
[^thorn22]: Mark Tarver, [THORN 22 the last mark](https://groups.google.com/g/qilang/c/rswoJIXYMb0/m/Hu1ECqRuCQAJ), 13 November 2026
