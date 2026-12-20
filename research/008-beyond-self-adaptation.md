# Milestone 008 — Beyond self-adaptation: what can a system reorganize?

## Purpose

Return to the project's central question after the exploratory systems-of-systems branch began concentrating on authority and trust-root recovery.

The question is not simply whether software can change its own architecture. Existing research has demonstrated runtime architectural reconfiguration and self-management. The more demanding question is what determines the range of structures a system can create, replace, and make operational—and whether the system can participate in changing those determinants.

This milestone is a literature boundary check, not a claim of novelty.

## 1. Self-adaptive systems are already capable of substantial change

Self-adaptive systems research is a mature field. A systematic literature review covering 293 papers from 1990–2020 describes systems that monitor context and act on the system or its environment to sustain goals despite change. The field includes approaches ranging from predetermined reactive plans to dynamic, proactive, structural adaptation.

Source:
- Wong, T., Wagner, M. & Treude, C. (2022). *Self-adaptive systems: A systematic literature review across categories and domains*. Information and Software Technology, 148, 106934. https://doi.org/10.1016/j.infsof.2022.106934

Dynamic software architecture research goes beyond parameter tuning. It includes systems that modify components, connectors, and architectural structure during execution. A system may qualify as self-managing when it initiates, selects, implements, and assesses architectural changes itself, without external user assistance.

Source:
- Bradbury, J. S., Cordy, J. R., Dingel, J. & Wermelinger, M. (2004). *A Survey of Self-Management in Dynamic Software Architecture Specifications*. WOSS. https://www.sqrlab.ca/papers/WOSS2004.pdf

Therefore, neither autonomous reconfiguration nor internally selected architectural change is, by itself, a novel target for this project.

## 2. Existing work also reaches into requirements and runtime models

Autonomic-computing research has explored making requirements available as runtime objects. Such systems can reason about goals and manipulate goal models as conditions change. Runtime models can be causally connected to the running system and used to guide adaptation or generate software artifacts.

A survey of autonomic methods in digital service ecosystems describes work on requirements reflection, runtime goal models, dynamic generation, and runtime architectural evolution. It also reports that none of the reviewed methods fully satisfied the survey's comparison framework for service engineering in digital service ecosystems.

Source:
- Abeywickrama, D. B. & Ovaska, E. (2017). *A survey of autonomic computing methods in digital service ecosystems*. Service Oriented Computing and Applications, 11, 1–31. https://doi.org/10.1007/s11761-016-0203-8

This matters because the boundary cannot be drawn simplistically between systems that change components and systems that change goals. Existing research has already explored runtime representations of requirements and changes to those representations.

## 3. The unresolved distinction must be more precise

A useful provisional distinction is between four levels:

1. **Structural change:** changing components, connections, deployment, or composition.
2. **Mechanism change:** changing the processes that monitor, decide, plan, or enact structural changes.
3. **Organizational change:** changing the relationships and dependencies that make the system a coherent operating organization.
4. **Generative change:** creating or acquiring capabilities, mechanisms, or organizational forms not already enumerated as available alternatives.

These levels are analytical distinctions for investigation, not a proven hierarchy. A system may combine them, and existing work may cover parts of more than one.

The central question is not whether a system can rewrite code or swap components. It is whether the system can produce and validate new ways of organizing its own operation when its existing organizational repertoire is inadequate.

Even that formulation needs testing against work on runtime synthesis, evolutionary computation, self-organization, open-ended evolution, and autonomic systems.

## 4. What remains uncertain

The reviewed literature supports several conclusions:

- Runtime architectural reconfiguration is established.
- Systems can initiate and select some of their own architectural changes.
- Runtime goal and requirements models have been studied.
- Dynamic generation of software artifacts has been explored.
- Self-adaptation is not limited to fixed parameter adjustment; structural and proactive forms exist.

The evidence reviewed here does **not** establish that a general computational system can:
- identify when its existing organizational model is inadequate rather than merely misconfigured;
- invent and integrate an organizational form outside its predefined adaptation repertoire;
- create or replace the mechanisms by which it evaluates possible organizational changes;
- maintain coherent operation through such changes without relying on a fixed external designer-specified architecture or evaluator.

These are provisional boundaries, not claims that no research has addressed them. Each requires a broader literature search and counterexamples.

## 5. Re-centred research question

> Can a computational system recognize the limits of its current organization and generate, evaluate, and establish a different organization through which it can continue operating?

This question keeps the project focused on the relationship between organization, capability, and continuity. It does not assume that the answer is positive, that the system must be a single entity, or that it must imitate biological life.

## 6. What not to do next

- Do not treat self-modification as proof of self-organization.
- Do not treat runtime architecture synthesis as proof of open-ended organizational generation.
- Do not assume a fixed set of goals or constraints is always sufficient—or that changing them is automatically desirable.
- Do not make trust governance, distributed authority, or identity the main subject unless they directly constrain the central question.
- Do not move to implementation before the conceptual distinctions survive comparison with existing systems and counterexamples.

## 7. Next investigation

Examine work on **open-ended evolution, evolutionary computation, runtime synthesis, and self-organizing software**.

The specific test is whether these fields have produced systems that generate genuinely new functional or organizational possibilities, rather than selecting or recombining possibilities already bounded by a designer-specified representation, fitness function, environment, or adaptation mechanism.

The investigation should identify concrete systems, what they actually generate, what remains fixed, and how novelty is measured. If an existing field already answers the central question, the project must acknowledge that rather than rename the result.
