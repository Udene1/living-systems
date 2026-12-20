# Milestone 006 — Trust, invariance, and viable change

**Status:** Literature examination and provisional synthesis  
**Date:** 2026-12-20  
**Question:** What can change inside a system while it continues to satisfy the conditions required for its operation—and how can that be known when the mechanisms doing the changing are themselves mutable?

## 1. Why this question follows from the previous work

Milestone 004 separated self-reference, reflection, self-modification, bootstrapping, and self-maintenance. It ended with a problem: if a system can alter the mechanisms that evaluate its changes, what supports confidence in the transition?

The first temptation is to posit an immutable core. That may be useful in some designs, but it is not yet a demonstrated necessity. A second temptation is to posit an independent verifier. That also needs examination: independence can be partial, and supposedly independent mechanisms can share failure causes.

The research question is therefore narrower than “what must never change?” It is:

**What properties must hold across a change, what mechanisms can establish that they still hold, and what assumptions do those mechanisms depend on?**

## 2. Invariants are specified properties, not magic foundations

In formal methods and distributed computing, an invariant is a property that holds across the states or transitions under consideration. It is useful because it allows reasoning about a system without requiring every possible execution to be inspected individually.

Dijkstra's work on self-stabilization makes the role of the specification unusually clear. He defines a global criterion for what counts as a legitimate system state. Local processes, with only limited information about their neighbours, must collectively converge toward a state satisfying that criterion. Once in a legitimate state, each allowed move must preserve legitimacy.

Two points matter here:

1. The set of legitimate states is specified for the problem. It is not discovered automatically by the algorithm.
2. The guarantee concerns a system whose transition rules are given. The classic result does not say that arbitrary corruption or replacement of the algorithm itself can be repaired.

Self-stabilization is therefore a strong result about recovery from arbitrary system states under a fixed algorithm and its assumptions. It is not a general solution to safe self-rewriting.

Sources:
- Dijkstra, E. W. (1974), *Self-stabilizing systems in spite of distributed control*. https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html
- Kshemkalyani and Singhal, *Distributed Computing: Principles, Algorithms, and Systems*, chapter 17. https://doi.org/10.1017/CBO9780511805318.018

## 3. Viability theory: continuity may mean staying inside a viable region

Control theory offers a different perspective. Viability theory studies whether a system can continue evolving while satisfying specified state constraints. The **viability kernel** of a constraint set is, roughly, the largest subset from which there exists an admissible control strategy that keeps the trajectory within the constraint set.

This is important because it does not require the system to remain in one exact state. Many different states and trajectories may be viable. Change is compatible with continuity when the system remains within a region from which the required constraints can continue to be satisfied.

But the result is conditional:
- the system dynamics must be modelled;
- the constraint set must be specified;
- admissible controls must be defined;
- the assumptions used in the analysis must hold.

Viability theory does not independently tell us which constraints deserve to be preserved, whether the model is accurate, or whether the chosen constraints capture the identity of a computational system.

**Research implication:** continuity may be better understood as preservation of some properties or capacities across a range of changing states, rather than preservation of a fixed implementation. This is a hypothesis to test, not a conclusion that a software system has a viability kernel in the formal control-theoretic sense.

Source: Aubin, J.-P., *A Survey of Viability Theory*, SIAM Journal on Control and Optimization. https://doi.org/10.1137/0328044

## 4. Runtime assurance: use an advanced mechanism without trusting it completely

The Simplex architecture addresses a practical version of the problem. A complex or advanced controller may perform well but be difficult to verify. A separate safety controller and a verified decision mechanism monitor it and take over when necessary.

This gives a useful pattern:
- an advanced component may be powerful and difficult to verify;
- a simpler component may provide a narrower, better-understood fallback;
- a supervisory mechanism determines when control must transfer.

NASA research continues to formalize runtime assurance for autonomous systems, including systems with black-box or learning-enabled components.

However, Simplex does not remove the trust problem. Its guarantees depend on assumptions about the safety controller, switching logic, system model, monitoring frequency, and the ability to intervene before an unsafe state is reached. The trusted mechanism is not outside all possible failure; it is a smaller, more constrained object for which stronger assurance is sought.

**Important distinction:** runtime assurance can protect a system while an advanced component is unverified. It does not establish that the advanced component can safely rewrite the assurance mechanism itself.

Sources:
- Johnson et al., *Real-Time Reachability for Verified Simplex Design*. https://doi.org/10.1109/RTSS.2014.21
- Slagel et al., NASA, *A Formal Verification Framework for Runtime Assurance* (2024). https://ntrs.nasa.gov/citations/20230017350

## 5. Independent evaluators can fail together

A natural response to self-verification limits is to use multiple independently developed evaluators. N-version programming explored this idea: create several versions of a program and compare or vote on their outputs, expecting independent failures to be less likely to coincide.

Experiments challenged the independence assumption. In a well-known study, 27 independently developed program versions showed substantially more coincident failures than statistical independence would predict. Shared specifications, difficult cases, common algorithms, tools, platforms, and assumptions can create correlated failures.

This matters beyond software voting. Two evaluators are not genuinely independent merely because they are separate processes, different models, or separately written programs. They may share:
- the same mistaken specification;
- the same training data or conceptual assumptions;
- the same runtime, libraries, or hardware;
- the same incomplete observations;
- the same mistaken model of the environment.

**Finding:** multiplicity is not the same as independence. Any claim that one mechanism can validate another must state what they share and what failure modes remain common.

Sources:
- Knight and Leveson, *An Experimental Evaluation of the Assumption of Independence in Multiversion Programming* (1986). https://doi.org/10.1109/TSE.1986.6312924
- NASA Technical Reports Server, *Analysis of faults in an N-version software experiment*. https://ntrs.nasa.gov/citations/19900041359

## 6. A monitor can be uncertain about what happened

Runtime verification evaluates execution traces against formal specifications. But the monitor does not necessarily receive a complete, precise account of execution. Events may be missing, delayed, ambiguous, or imprecise. In those cases, a sound monitor may be unable to deliver a definite verdict.

This creates a further distinction:
- the system is safe;
- the system is unsafe;
- the available evidence is insufficient to determine which is true.

Treating the third case as the first would turn absence of evidence into evidence of safety. Treating it as the second in every case could make the system unusably conservative.

A system capable of revising its own organization must therefore account not only for properties and evaluators, but also for the quality and completeness of observations on which evaluation depends.

Source: Taleb, Hallé, and Khoury (2023), *Uncertainty in runtime verification: A survey*. https://doi.org/10.1016/j.cosrev.2023.100594

## 7. What the literature establishes—and what it does not

### Established results and techniques

- Invariants can define properties preserved by transitions.
- Self-stabilizing distributed algorithms can converge from arbitrary states to specified legitimate states under their algorithmic assumptions.
- Viability theory studies the largest regions from which constraints can be maintained under admissible controls.
- Runtime assurance can combine a complex, difficult-to-verify component with a more constrained safety mechanism.
- Independent software versions can exhibit correlated failures.
- Runtime monitors can be unable to reach a sound verdict when observations are incomplete or imprecise.

### Boundaries of those results

None of these results, individually or together, establishes a general method for a system to:
- change its own architecture, governing mechanisms, and evaluators;
- establish that the change preserves its identity or essential organization;
- recover if the change corrupts the mechanisms responsible for recovery;
- guarantee that its model of the environment remains valid;
- determine which properties should count as essential without an adopted specification or external justification.

The gap is not proof that no such method exists. It is a precise statement of what the examined results do not yet demonstrate.

## 8. A more careful model of continuity

The research so far suggests that “the system remains the same” is too vague to serve as a technical condition.

At least four distinct claims could be meant:

1. **State continuity:** the system's state changes through an allowed sequence rather than an uncontrolled discontinuity.
2. **Functional continuity:** selected functions remain available throughout or after the change.
3. **Organizational continuity:** the relationships and processes that constitute the system remain sufficiently connected or are successfully reconstructed.
4. **Historical continuity:** the later system has an accountable causal lineage from the earlier one, even if its structure changes substantially.

These claims are not equivalent. A system may preserve its function while replacing almost every component. It may preserve its files and processes while losing the relationships that made it useful. It may restart from a backup and recover a previous configuration without preserving uninterrupted operation.

This classification is proposed for investigation. It is not a settled taxonomy in the literature.

## 9. Revised working hypothesis

A system capable of substantial self-reconstruction may not need every component to be immutable. It may instead need a way to distinguish:

- changes that preserve required properties;
- changes that temporarily suspend some properties but allow recovery;
- changes that irreversibly destroy required capacities;
- changes for which the system cannot determine the outcome with sufficient confidence.

The critical research problem is not simply finding an unchangeable core. It is understanding whether a system can preserve or reconstruct the conditions of its own viability while the mechanisms, models, and evaluators involved are themselves subject to change.

This remains unproven.

## 10. Questions now worth investigating

1. Is organizational continuity definable without assuming a fixed set of components?
2. Can a system's viable region be learned or revised without making the viability test circular?
3. Can assurance mechanisms themselves be changed through staged transitions while retaining a meaningful recovery path?
4. What forms of independence between evaluators are technically meaningful, rather than merely organizational or cosmetic?
5. How should a system behave when its evidence is insufficient to determine whether a proposed change is safe?
6. Can a system recover from corruption of its own change and recovery mechanisms, or must some recovery capacity remain external?
7. What is the minimum continuity needed for a system to count as a continuation rather than a replacement?

## Sources

1. Dijkstra, E. W. (1974). *Self-stabilizing systems in spite of distributed control*. Communications of the ACM, 17(11), 643–644. https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html
2. Kshemkalyani, A. D., & Singhal, M. *Distributed Computing: Principles, Algorithms, and Systems*, chapter 17. https://doi.org/10.1017/CBO9780511805318.018
3. Aubin, J.-P. *A Survey of Viability Theory*. SIAM Journal on Control and Optimization. https://doi.org/10.1137/0328044
4. Johnson, T. T., et al. *Real-Time Reachability for Verified Simplex Design* (2014). https://doi.org/10.1109/RTSS.2014.21
5. Slagel, J. T., et al. *A Formal Verification Framework for Runtime Assurance* (2024). NASA Technical Reports Server. https://ntrs.nasa.gov/citations/20230017350
6. Knight, J. C., & Leveson, N. G. (1986). *An Experimental Evaluation of the Assumption of Independence in Multiversion Programming*. https://doi.org/10.1109/TSE.1986.6312924
7. Taleb, R., Hallé, S., & Khoury, R. (2023). *Uncertainty in runtime verification: A survey*. https://doi.org/10.1016/j.cosrev.2023.100594

---

**Research discipline:** Do not assume an immutable core is necessary. Do not assume multiple evaluators are independent. Do not equate recovery from arbitrary state corruption with recovery from arbitrary changes to the system's own rules or implementation. State every guarantee together with its assumptions.
