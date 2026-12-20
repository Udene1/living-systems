# Milestone 004 — The problem of self-reference

**Status:** Preliminary research  
**Date:** 2026-12-20  
**Classification:** Established results, conceptual distinctions, and working hypotheses

## 1. Research question

Can a computational system inspect and revise the mechanisms that govern its own operation without requiring an infinite sequence of external controllers?

This question contains several problems that are often conflated:

- **Self-reference:** a system can represent or refer to itself.
- **Reflection:** a system can inspect aspects of its own execution or semantics and act on that representation.
- **Self-modification:** a system can change some of its own code, state, rules, or structure.
- **Bootstrapping:** a system can construct or rebuild part of the machinery needed to operate or develop itself.
- **Self-maintenance:** processes within the system contribute to preserving the organization that makes it a continuing system.

None of these properties, by itself, establishes the others. In particular, a program that prints its own source is self-referential in a narrow technical sense; it is not thereby self-understanding, self-maintaining, or capable of open-ended development.

## 2. Reflection: making execution available for inspection

In programming-language research, reflection broadly means the ability of a program to reason about and act upon itself. A reflective system can make aspects of a running program available as data, inspect or transform that representation, and potentially reinstate it as running computation.

A useful distinction is:

- **Reification:** turning some aspect of a running computation into a representation that can be inspected or manipulated.
- **Reflection:** using a representation to affect the running computation or the rules under which it executes.

Reflective towers model multiple levels: an object-level program is interpreted by a meta-level program, which is itself interpreted at a higher level. Each level can, in suitable designs, inspect or influence the level below.

This makes the apparent regress visible rather than magically eliminating it. The tower can be conceptually unbounded while an implementation uses a default interpreter for levels above the explicitly modified level.

**Important result:** reflection can make the semantics of a program modifiable from within the programming system. But the existence of reflective towers does not prove that every part of a physical computing system can be changed from within itself. Hardware, power, memory, execution substrate, and external services remain relevant boundaries.

Source: Nada Amin (2021), *Reflective Towers of Interpreters*, SIGPLAN.  
https://blog.sigplan.org/2021/08/12/reflective-towers-of-interpreters/

Related foundational work: Brian Cantwell Smith, *Reflection and Semantics in Lisp* (1984).  
https://dl.acm.org/doi/10.1145/800055.802036

## 3. Kleene's Recursion Theorem: self-reference is mathematically possible

A central result in computability theory is Kleene's Recursion Theorem.

Informally, for any computable transformation of program descriptions, there is a program whose behaviour is equivalent to the result of applying that transformation to its own description.

One way to read this: a program can be constructed so that it can refer to its own description while carrying out a computation.

This is a rigorous answer to a narrow but important question: self-reference is not inherently contradictory in computation.

However, the theorem does **not** say that a program:
- understands its own behaviour;
- can correctly predict all of its future behaviour;
- can determine whether arbitrary programs will halt;
- can safely modify itself;
- can create capabilities beyond what its computational resources and environment permit;
- can preserve its identity through arbitrary transformations.

It establishes a fixed-point property about computable program descriptions and behaviour, not a general theory of autonomous self-development.

Sources:
- Stephen A. Fenner (2024), *CSCE 551 — Notes on Self-Reference in Computation*, section 1. https://cse.sc.edu/~fenner/csce551/self-reference.pdf
- Stanford Encyclopedia of Philosophy, *Recursive Functions*, section 3.4. https://plato.stanford.edu/entries/recursive-functions/

## 4. The infinite regress: reflective towers do not make the problem disappear

Suppose level 0 is the system being changed. Level 1 examines and changes level 0. But what evaluates level 1? A level 2 could do that, and level 3 could evaluate level 2.

A reflective tower gives a formal model for this arrangement. Its conceptual levels may continue indefinitely, while practical implementations can use a default evaluator above a modified level.

This yields an important correction to our earlier framing:

**We should not assume that a successful self-modifying system must eliminate every meta-level or find one final controller that validates all others.**

Instead, we should investigate alternative ways to manage the regress:

1. **A stable base:** some small execution mechanism remains outside the system's ordinary self-modification.
2. **Recursive interpretation:** the evaluator is itself represented and evaluated within the same general machinery.
3. **Distributed evaluation:** no single meta-controller validates every change; separate mechanisms examine different properties.
4. **External validation:** independent operators, machines, tests, or physical constraints provide checks that the system cannot supply by itself.
5. **Bounded change:** the system may revise some layers while deliberately treating others as protected during a particular transition.

These are candidate strategies, not equivalent solutions. Each moves the boundary of what can be changed and what must be trusted.

## 5. Bootstrapping: a system can help construct its own tools

Self-hosting compilers and bootstrapped language implementations provide practical examples of recursive construction.

A compiler written in the language it compiles can be used to build a new version of itself. This is not creation from nothing. The process depends on an initial compiler or another trusted route capable of producing the first executable version.

The important lesson is that a system can participate in reproducing and improving the tools used to develop it, while still relying on an initial substrate and a chain of trust.

Von Neumann's work on self-reproducing automata offers another important distinction. A self-reproducing automaton requires an organization that can construct a copy, including the description and construction mechanisms involved. The study of cellular automata shows that self-reproduction can be formally investigated in discrete computational systems.

Sources:
- Stanford Encyclopedia of Philosophy, *Cellular Automata*, section 1.3. https://plato.stanford.edu/entries/cellular-automata/
- Stanford Encyclopedia of Philosophy, *Recursive Functions*, section 3.4. https://plato.stanford.edu/entries/recursive-functions/

**Research implication:** self-construction should be studied as a chain of transformations with explicit initial conditions, resources, and validation—not as a system spontaneously creating itself from nothing.

## 6. The boundary imposed by undecidability

Self-reference is powerful, but it also exposes limits.

For sufficiently expressive general-purpose computational systems, there is no universal algorithm that can correctly decide every nontrivial semantic property of every possible program. The halting problem is a canonical example: no general procedure can decide for every program and input whether that computation will eventually halt.

This does not mean useful verification is impossible. Specific programs, restricted languages, bounded executions, invariants, proof systems, tests, and carefully chosen abstractions can all support meaningful guarantees.

It does mean that Living Systems must not assume it can perfectly predict or prove every consequence of arbitrary self-modification.

**A credible theory must specify what can be verified, under which assumptions, with what degree of confidence, and by whom or by what mechanism.**

Source: Stanford Encyclopedia of Philosophy, *Recursive Functions*, sections 3.2 and 3.4.  
https://plato.stanford.edu/entries/recursive-functions/

## 7. A provisional distinction: what can change, and what must remain available?

The following table is a research framework proposed for this project, not an established taxonomy.

| Domain | Example | Central question |
|---|---|---|
| Self-description | Model of current components and processes | Is the representation accurate and sufficiently current? |
| Self-interpretation | Mechanism that interprets its own rules | Can the interpreter itself be inspected or replaced? |
| Self-modification | Change code, rules, or component relationships | How is the transition evaluated and recovered? |
| Self-construction | Build or acquire new mechanisms | What initial tools and resources make construction possible? |
| Self-validation | Assess correctness and consequences | Which claims can be proven, tested, or independently checked? |
| Self-continuity | Preserve identity and essential functions through change | What must remain invariant, and who defines it? |

The most difficult issue is not whether all six can exist in one system. It is how their dependencies interact when one is changed by another.

## 8. A candidate model of bounded self-revision

We should not adopt this as an architecture yet, but it may help make the research question concrete.

Imagine a system with a current organization O. It proposes a transformation T that would produce a new organization O'.

Before the transition, it needs to answer different questions:

- **Feasibility:** can T actually be executed with available resources?
- **Correctness:** does T achieve its stated technical purpose?
- **Continuity:** which properties of O must remain true in O'?
- **Recoverability:** if the transition fails, can the system return to a viable state?
- **Authority:** is the system permitted to make this particular change?
- **Evidence:** what observations or proofs support the decision?

No single evaluator is automatically qualified to answer all six. Some checks may be internal, others independent, and some may require human authorization.

This suggests that the regress problem may be better framed as a problem of **trust boundaries and assurance**, rather than a search for one ultimate self-evaluating mechanism.

## 9. Preliminary findings

### Established

- Computational self-reference is formally possible; Kleene's Recursion Theorem establishes a powerful fixed-point result.
- Reflective programming systems can inspect and modify aspects of their own execution semantics.
- Reflective towers explicitly model the relationship between object-level and meta-level computation.
- Self-hosting and bootstrapping show how a system can help construct the tools used to implement or improve itself.
- Self-reference and general computation bring undecidability limits; arbitrary program behaviour cannot be perfectly decided in every case.

### Working hypotheses

- The infinite regress may not need to be eliminated; it may need to be bounded, distributed, or managed through explicit trust relationships.
- A system may be able to revise many of its own foundations while retaining a small, replaceable or externally assured execution substrate.
- Self-revision may require a separation between the ability to propose changes and the authority to commit them.
- A coherent theory of Living Systems will need to explain how self-description, self-modification, self-construction, validation, and continuity depend on one another.

### Not established

- That a system can safely revise every mechanism responsible for its own safety.
- That an entirely self-contained system can establish the correctness of all its own transformations.
- That reflective programming or self-hosting amounts to constitutive autonomy.
- That a computational system can create genuinely new capabilities without relying on pre-existing general-purpose mechanisms, external resources, or environmental affordances.
- That there is one universal invariant that defines system identity through all possible changes.

## 10. Questions for the next investigation

1. Is an immutable core actually necessary, or is it merely a practical engineering strategy?
2. Can trust be distributed across components that are themselves changeable?
3. What is the difference between a system changing its implementation and changing the principles by which it determines what counts as a valid implementation?
4. Can independent verification remain meaningful when the verifier and the system being verified share the same assumptions or substrate?
5. How do living systems maintain viable organization without relying on a single central controller?
6. Is there a meaningful computational analogue of a system that produces the mechanisms required to reproduce its own organization?

## 11. Research discipline

Do not describe self-reference as self-awareness. Do not describe self-modification as intelligence. Do not describe self-reproduction as autonomy. Do not describe a fixed point as proof of correctness.

The next milestone should examine the **trust and invariance problem**: what, if anything, must remain stable for a system to revise its own foundations without losing the ability to distinguish viable change from organizational collapse.
