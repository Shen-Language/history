<!-- The story at the top of the page. README.md explains the format. -->

In 1990 Mark Tarver had an idea about type checking. Following it through took three languages and more than thirty years.

## SEQUEL

1989 to 1994

### 1989: A tool for writing Lisp faster

Mark Tarver is a research assistant at Edinburgh’s Laboratory for Foundations of Computer Science, working in Lisp. To save himself time he writes a 700-line program that turns functions defined by pattern matching into reasonably efficient Lisp.

### 1990: Type checking is deduction

Cycling in the Lake District that spring, he sees that a language’s type system could be written down as rules of logic, and that those rules could be compiled into a fast type checker. Researchers in type theory could then read the type system, experiment with it and extend it.

```code An illustration, not a historical document: the standard rule for applying a function, in Shen’s notation
F : (A --> B);  X : A;
______________________
(F X) : B;
```

It takes another fifteen years to make the idea work completely.

### 1992: SEQUEL is introduced

The first version of the idea is SEQUEL, the SEQUEnt processing Language. It carries type rules for more than 300 Common Lisp functions, and it also lets people build theorem provers by typing in the rules of a logic. The paper, [“A Language for Implementing Arbitrary Logics”](https://ijcai.org/proceedings/1993/115), appears at IJCAI in 1993.

### 1994: A theorem prover in 6,000 lines

Andrew Adams rebuilds the Boyer-Moore theorem prover in SEQUEL for his master’s project. His 6,000 lines generate nearly 30,000 lines of Common Lisp, and take several minutes to load and check on the workstations of the day.

SEQUEL 7.0, dated February 1994, survives in the [CMU AI Repository](https://www.cs.cmu.edu/Groups/AI/lang/lisp/code/tools/sequel/0.html).

## Qi

1998 to 2009

### 1998: Moving away from Lisp

SEQUEL was slow, tied to Common Lisp’s habits, and had no formal semantics. Tarver starts taking things out. Dropping overloading alone removes 10,000 lines of code.

### 1999: A theory, and a name

Over two years the language gains a formal type theory and a semantics. It is rewritten twice, and becomes consistent with the lambda calculus. Tarver, a Taoist, names it Qi, after the life force.

### 2003: Seven times faster

A new algorithm, T*, makes type checking seven times faster, and a proof of its correctness follows. Qi wins Tarver a Promising Inventor Award from the State University of New York.

### 2005: Qi goes public

Qi 6.1 is released in April, along with a web edition of the book *Functional Programming in Qi*. A new way of compiling Prolog has made the type checker four times faster again. Hardware aside, Qi checks programs nearly thirty times faster than SEQUEL did.

```chart Lines of code
SEQUEL, 1993 | over 23,000
Qi 6.1, 2005 | 6,500
```

### 2007: Faster, and on more Lisps

Four releases, from Qi 7.2 to 9.0, take Qi beyond CLisp to CMU Common Lisp, SBCL and Allegro. Yaroslav Kavenchuk contributes significantly to the SBCL port.

After arguments on the Lisp newsgroup about the speed of Lisp, Qi 9.0 adds a turbo mode that avoids repeating tests shared by overlapping patterns.

### 2008: Qi II

In November the language is released as Qi II, rewritten from the ground up, with lazy evaluation and a compiler that uses type information. A second edition of the book documents it. Updates follow into 2009.

## Shen

2009 to today

### 2009: How little does a language need?

Speaking at the European Lisp conference in Milan, Tarver proposes a language like Qi resting on so few instructions that it could be moved to almost any platform.

```chart Built-in functions needed
Common Lisp offers | over 700
Qi used | 118
Shen, 2011 | 43
```

### 2011: Shen

A public appeal in 2010 pays for the work. Shen appears in September 2011, running on 43 instructions known as KLambda. It is named for the highest form of energy in Taoism, and the Chinese word for spirit.

### 2011–13: One language, many platforms

The small core does its job. Within eighteen months of its release, Shen runs on Common Lisp, Scheme, Clojure, JavaScript, Java, Python and Ruby.

### 2015: Open source

Shen 17 moves to the BSD license in February.

### 2018: A sleepless summer

During a hot summer’s insomnia, Tarver writes a version of Shen’s parser generator whose output can itself be type checked. He describes it as the start of a new chapter.

### 2021: Every line rewritten

After working on it privately from 2019, he releases a new kernel with every line rewritten: a new Prolog that can run for hours in limited memory, and a clean separation between a symbol and the function it names. It begins the S series, which modern Shen runs on.
