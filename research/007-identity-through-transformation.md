# Milestone 007 — Identity through transformation

**Status:** Literature examination and conceptual analysis  
**Date:** 2026-12-20  
**Question:** When a system changes its components, functions, and internal organization, what would justify treating it as the same continuing system rather than a successor, copy, or replacement?

## 1. The unresolved problem

Milestone 006 distinguished state, functional, organizational, and historical continuity. That classification exposed a deeper issue: continuity of some properties does not automatically settle identity.

A system can preserve its function while replacing its implementation. A copy can inherit the complete state of another system. Two systems can emerge from one, or one system can emerge from two. A restored backup can reproduce an earlier configuration after the original process has ceased to operate.

Calling all of these events “the same system continuing” would erase distinctions that may matter technically.

The task is not to decide in advance that one particular definition of identity is correct. It is to examine the candidate criteria and determine what each can and cannot distinguish.

## 2. Organizational continuity in biology

DiFrisco and Mossio examine the identity of organisms through developmental change. Their account does not require the same material components or the same set of functions to remain present throughout an organism's life.

They propose **organizational continuity**: a continuous causal process in which successive organizational regimes depend on preceding regimes through the ongoing realization of closure of constraints.

The important detail is that the particular constraints and their relationships can change. A later organizational regime need not preserve the same components or functional arrangement as an earlier one. What matters in their account is the causal continuity of the organized process.

This is a useful challenge to component-based identity. It suggests that a system's persistence may depend on how its organization is regenerated, rather than on the preservation of a fixed inventory.

However, this is a theory developed for biological individuality. It is not already a theory of software identity, and its concepts cannot simply be transferred without identifying their computational counterparts.

Source: DiFrisco, J. & Mossio, M., *Diachronic Identity in Complex Life Cycles: An Organizational Perspective*. Open manuscript archived at HAL.  
https://hal.archives-ouvertes.fr/hal-02189255

## 3. Organizational continuity is not sufficient

The same paper identifies a problem with treating organizational continuity as a complete identity criterion.

A parent and its offspring may be causally and organizationally continuous. Yet they are not simply one individual. Similarly, two organisms that fuse may each be organizationally continuous with the resulting system, but both cannot straightforwardly be identical to that one resulting individual.

The authors therefore examine changes in the number of organized systems:
- **Fission:** one organized system gives rise to multiple organized systems.
- **Fusion:** multiple organized systems become one organized system.
- **Reproduction:** a new individual emerges through a process causally dependent on an existing one.

Their analysis requires more than continuity alone to distinguish development from reproduction. It considers the organization and dependence relations involved in these transitions.

**Finding:** A causal chain is not enough to establish numerical identity. A system can cause, produce, or contribute to another system without being identical to it.

This is directly relevant to any proposed computational system that can copy, fork, merge, migrate, or reconstruct itself.

Source: DiFrisco & Mossio, sections 3–4.  
https://hal.archives-ouvertes.fr/hal-02189255

## 4. The observer and the boundary problem

A system is not always individuated by simply listing its physical components.

In systems theory, the observer's question helps determine which components, relations, boundaries, and behaviours are relevant to a particular description. Second-order cybernetics makes the observer explicit, including cases where the observer is itself part of the system being examined.

Axelsson's 2025 analysis of second-order cybernetics and systems-of-systems engineering highlights this issue. It describes how constituent systems may observe and model the larger system while remaining autonomous participants in it. It also notes that the system boundary and purpose are partly features of the observer's description.

This does **not** mean that systems are imaginary or that any boundary is equally valid. Physical and causal relations constrain defensible descriptions. It means that a claim such as “this is one system” should identify the level of analysis and the purpose for which the boundary is being drawn.

For Living Systems, several boundaries may coexist:
- the running computational process;
- the logical service presented to users;
- the collection of resources and processes that maintains the service;
- the organization that controls or funds those resources;
- the wider environment of models, APIs, machines, people, and institutions.

These are not necessarily one entity. A claim about the continuity of one does not establish continuity of all the others.

Source: Axelsson, J. (2025), *Implications of Second-Order Cybernetics and Autopoiesis on Systems-of-Systems Engineering*, Systems 13(2), 119.  
https://doi.org/10.3390/systems13020119

## 5. Computational cases that expose different identity criteria

The following are thought experiments, not claims that existing systems possess biological identity.

| Case | What remains continuous? | What becomes uncertain? |
|---|---|---|
| Process restart from a checkpoint | State may be restored; execution history is interrupted | Is the restarted process the same process or a successor with inherited state? |
| Live migration between machines | Service, state, and perhaps execution can be transferred | Does physical substrate matter to the identity being tracked? |
| Complete clone | State and organization may initially be equivalent | Which instance, if either, is numerically identical to the source? |
| Fork into two agents | Both inherit causal history and initial organization | Can one predecessor have two distinct continuations? |
| Merge of two agents | Both histories contribute to one successor | Does the successor continue either predecessor, both, or neither? |
| Rewrite of the execution engine | The service may remain available while its substrate changes | Which organizational relations must survive for this to count as continuity? |
| Rebuild after total loss | A design, data, or specification may survive externally | Is this recovery of the original system or construction of a replacement? |

These cases show why “same code,” “same state,” “same function,” and “same history” are not interchangeable identity tests.

## 6. A critical distinction: identity of what?

The question “Is it the same system?” is incomplete until the entity being tracked is specified.

Consider a service running on a cloud platform:
- The process may be replaced.
- The machine may be replaced.
- The service endpoint may remain unchanged.
- The database may be migrated.
- The operator may change.
- The service's purpose may change.
- The organization responsible for it may dissolve.

Some observers may reasonably say the service continued. Others may say the original organization or process ended. These judgments can differ without contradiction if they refer to different entities.

A technical theory should therefore avoid treating a single identity label as if it settles continuity at every level.

## 7. What this contributes to Living Systems

The original research question concerns a system that may construct and reorganize the organization through which it operates.

If the system changes only its components, identity may be relatively easy to track. If it changes the relationships that define its organization, the question becomes harder. If it produces copies or merges with other systems, identity may branch or become ambiguous.

A stronger research model may need to distinguish:

1. **Component lineage:** which resources or components were inherited, replaced, copied, or newly created?
2. **Causal lineage:** which earlier processes caused or enabled the later organization?
3. **Organizational continuity:** which self-maintaining relationships persisted or were regenerated?
4. **Functional continuity:** which capabilities remained available, and to whom?
5. **Boundary continuity:** are we tracking the same entity at the same level of analysis?
6. **Multiplicity:** did one system become several, or several become one?

This is a proposed analytical checklist, not a settled theory or implementation schema.

## 8. A possible correction to the project's central question

We have repeatedly asked whether a computing system can maintain continuity while reorganizing itself.

That formulation may conceal an assumption: that there is one clearly identifiable system whose continuity can be evaluated from the inside.

But in distributed and self-reorganizing environments, the relevant entity may itself change. The system may create new subsystems, delegate functions, discard components, or participate in larger systems. Its boundaries may be nested, overlapping, or contested.

A more precise question may be:

**Under what conditions can an evolving organization be tracked as a continuing computational individual when its components, functions, boundaries, and number of constituent systems can change?**

This does not replace the project's original question yet. It makes one of its hidden assumptions explicit.

## 9. Findings and limits

### Supported by the examined literature

- Biological identity can be analysed through causal and organizational continuity rather than material sameness.
- Organizational regimes can change substantially during the life of an organism.
- Organizational continuity alone can fail to distinguish development from reproduction.
- Fission and fusion create difficult cases for numerical identity.
- Systems-of-systems research recognizes that constituent systems can be autonomous observers and participants in a larger system.
- System boundaries and purposes should be made explicit in system descriptions.

### Not established

- That biological organizational continuity is the correct criterion for computational identity.
- That computational systems need a single persistent identity.
- That a forked system must have one uniquely correct successor.
- That a service, process, organization, and computational agent should share the same identity criterion.
- That an internally generated account of identity is sufficient to settle how external parties should identify or treat the system.

## 10. Questions for further work

1. Does a self-organizing computational environment need to be one identifiable entity, or can it be a changing population of related systems?
2. When one system forks, should the resulting systems be understood as successors, copies, descendants, or new individuals?
3. Can two systems merge organizationally without losing their separate identities?
4. Is continuity possible across a period in which no active process exists, provided a recoverable organization is preserved elsewhere?
5. Who or what determines the relevant boundary when internal and external descriptions disagree?
6. Can a system itself maintain multiple identity descriptions for different levels of analysis without collapsing them into one?
7. What would count as evidence that an organization has ended and a replacement has been created?

## Sources

1. DiFrisco, J. & Mossio, M. *Diachronic Identity in Complex Life Cycles: An Organizational Perspective*. HAL open manuscript. https://hal.archives-ouvertes.fr/hal-02189255
2. Axelsson, J. (2025). *Implications of Second-Order Cybernetics and Autopoiesis on Systems-of-Systems Engineering*. Systems, 13(2), 119. https://doi.org/10.3390/systems13020119
3. DiFrisco, J. (2018). *Biological Processes: Criteria of Identity and Persistence*. In *Everything Flows: Towards a Processual Philosophy of Biology*, pp. 76–95. https://doi.org/10.1093/oso/9780198779636.003.0004

---

**Research discipline:** Do not assume that causal continuity proves numerical identity. Do not assume that a copy is the original, or that a replacement is necessarily a new system. Specify what entity is being tracked, at what level, and for what explanatory purpose.
