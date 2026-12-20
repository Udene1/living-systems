# Milestone 010 — Continuity across organizational regimes

**Status:** New candidate direction; not a novelty claim  
**Date:** 2026-12-20

## 1. Why the previous candidate is not the destination

Milestone 009 proposed combining self-maintaining computational organization with a nontrivial information-processing task. A deeper prior-art search found that this intersection is already substantially explored:

- Dittrich and Matsumaru's *Organization-Oriented Chemical Programming* (2007) explicitly defines chemical computation as movement between closed, self-maintaining chemical organizations and demonstrates organization-oriented Boolean logic.
- Heylighen and Busseniers (2023) explicitly model autopoiesis and cognition using reaction networks and Chemical Organization Theory.
- Kriukov, Huskens, and Wong (2024) experimentally demonstrate programmable autocatalytic reaction networks that perform Boolean and polynomial-like functions with temporal and history-dependent outputs.
- Chemical Organization Theory already provides formal tools for closed and self-maintaining reaction networks, their organization hierarchies, and transitions between them.

Sources:
- Dittrich & Matsumaru (2007), *Organization-Oriented Chemical Programming*: https://users.fmi.uni-jena.de/~dittrich/p/DM2007his.pdf
- Heylighen & Busseniers (2023), *Modeling autopoiesis and cognition with reaction networks*: https://doi.org/10.1016/j.biosystems.2023.104937
- Kriukov et al. (2024), *Exploring the programmability of autocatalytic chemical reaction networks*: https://doi.org/10.1038/s41467-024-52649-z
- Heylighen, Beigi & Veloz (2024), *Chemical Organization Theory as a General Modeling Framework for Self-Sustaining Systems*: https://doi.org/10.3390/systems12040111
- Dittrich & Speroni di Fenizio (2005), *Chemical Organization Theory: Towards a Theory of Constructive Dynamical Systems*: https://arxiv.org/abs/q-bio/0501016

This means that "computation inside a self-maintaining reaction network" is not a defensible central novelty claim. Milestone 009 remains useful as a record of the investigation and its prior-art collisions, but its proposed first experiment should not be built as if the coupling itself were new.

## 2. A distinction the prior-art comparison exposed

Several literatures use the word *organization* for different objects. We must not conflate them.

1. **Autopoietic organization:** the network of production relations that constitutes and regenerates a unity. In strict autopoietic theory, structural components may change while the constitutive organization is maintained.
2. **Chemical organization (COT):** a closed and self-maintaining subset of species within a specified reaction network. A single fixed reaction network can contain many such organizations, and dynamics can move among them.
3. **Reaction-network structure:** the species, reaction rules, catalysts, and other relations that define the possible transformations.
4. **Computational program:** the rules or mechanisms that map an input or state to an output or transition.

A transition between two COT organizations does not, by itself, mean that the underlying reaction rules or autopoietic organization have changed. Dittrich and Matsumaru's organization-oriented programming keeps a reaction network as the design object and explains computation as movement among its organizations. That is different from a system changing the generative network that constitutes it.

## 3. The tension between persistence and transformation

Strict autopoietic accounts explain persistence through continued realization of the same organization. If the organization that constitutes the entity changes, the strict account may treat the former entity as having ended and a different one as having begun.

But the original project is interested in something more demanding: a computational individual that changes the organization through which it continues to operate.

There is a relevant biological literature on *organizational continuity*. DiFrisco and Mossio argue that diachronic identity may involve a continuous causal process linking successive organizational regimes, even when material and functional properties change. They also argue that organizational continuity alone is not sufficient to distinguish development of one individual from reproduction of another.

Montévil and Mossio (2020) develop a hybrid, bounded conception of organism identity combining historical and relational criteria. The validity of identity criteria is limited in time and context; a genealogical connection alone does not establish that every relevant property remains the same.

Sources:
- DiFrisco & Mossio, *Diachronic Identity in Complex Life Cycles: An Organizational Perspective* (2020): https://doi.org/10.4324/9781351066389-10
- Montévil & Mossio (2020), *The Identity of Organisms in Scientific Practice: Integrating Historical and Relational Conceptions*: https://doi.org/10.3389/fphys.2020.00611
- Montévil & Mossio (2015), *Biological organisation as closure of constraints*: https://doi.org/10.1016/j.jtbi.2014.12.005

This is not proof that the same criteria apply to computational systems. It gives us a sharper problem to investigate.

## 4. Candidate research question

> Can a computational individual change the generative organization that maintains it through a continuous transition between distinct self-maintaining regimes, without reducing its continuity to the fact that a successor was causally produced?

The key idea is not merely that the system can rewrite rules or that it can move between stable states. It is that the processes constituting the current computational individual can establish a new constitutive organization, transfer ongoing operation to it, and do so without an externally performed reconstruction or an unexamined identity assumption.

This candidate is deliberately not called "autopoietic computing." The existing literature already occupies that broad territory.

## 5. What must be distinguished

| Event | What happens | Identity question |
|---|---|---|
| Structural adaptation | Components change; constitutive organization remains | Usually treated as persistence under autopoietic criteria |
| State transition | The same rule network reaches another state or COT organization | Not necessarily a change in constitutive organization |
| Rule modification | Some executable or reaction rules change | Does not alone establish organizational transformation |
| Organizational regime transition | The network of relations that regenerates the entity changes | Does the same individual persist? |
| Replication | A successor is produced | Parent and offspring are not automatically one individual |
| Fission | One entity produces two viable successors | Which, if either, is the continuing individual? |
| Replacement | A new system is initialized from a description or copied state | Causal descent alone does not establish numerical identity |

## 6. A discriminating transition model

Before implementation, define two distinct generative regimes, A and B.

- Regime A is currently self-maintaining and performs a task.
- A's operations produce the components or relations required to establish B.
- Initially, B cannot maintain itself independently.
- During a transition interval, A and B coexist and interact.
- B eventually becomes capable of maintaining its own task and production processes.
- A's old processes then cease without an external controller rebuilding B.

The transition is not successful merely because B starts running. The test is whether B becomes a viable organization through a causal process that is continuous with A's own operations.

### Required controls

1. **Abrupt replacement:** stop A and instantiate B from a complete external description.
2. **Ordinary update:** replace a component or rule while keeping the same constitutive organization.
3. **Copy:** produce a second B from A's description while A continues.
4. **Fission:** allow A to establish two viable B organizations.
5. **Failed handover:** remove A before B can maintain itself.
6. **Overlapping transition:** establish B while A still provides some of the processes needed for continuity.
7. **False continuity:** retain a history log and a shared label while the actual production process is interrupted and restarted elsewhere.

### Measurements

- viability of each regime before, during, and after transition;
- which processes and constraints produce each regime's essential components;
- whether B's maintenance depends on A, on an external controller, or on B's own operations;
- causal dependency across the transition;
- persistence or replacement of the entity's boundary and task;
- whether transition can branch into multiple viable successors;
- whether an interruption or restart has occurred;
- whether the system can distinguish evidence of continuous transformation from evidence of copying or replacement.

A transition record is evidence about history; it is not itself proof of identity. Shared labels, logs, memory, or copied state cannot settle the question.

## 7. What would falsify this direction?

We should abandon or substantially revise the candidate if:

- it reduces to live software migration, rolling updates, or ordinary component replacement;
- an established formal model already demonstrates the same within-individual transition between constitutive regimes;
- the apparent continuity is only a lineage relationship between parent and successor;
- the transition requires a fixed external controller that performs the substantive reorganization;
- the system cannot distinguish one continuing entity from a copied or branched successor under the stated criteria;
- the notion of identity cannot be operationalized without choosing arbitrary retrospective criteria.

## 8. Current assessment

This is a more precise candidate than the self-producing-computation coupling in Milestone 009. It isolates a tension between two established ideas:

- self-maintaining organization explains how a system persists by regenerating the organization that constitutes it;
- evolution and development involve transitions between organizational regimes.

The unresolved design problem is whether a computational individual can perform such a transition within one ongoing process, rather than only through structural adaptation within a fixed organization or reproduction into a successor.

This is not yet a demonstrated gap. Organizational continuity is already a developed concept in theoretical biology; autopoietic automata, evolving chemical networks, and self-modifying programs are relevant computational precedents. We must compare their actual transition semantics before claiming anything new.

## 9. Next research task

Compare four classes of systems at the level of an individual transition, not just their high-level descriptions:

1. Autopoietic systems that preserve organization while changing structure.
2. Chemical organization systems that move between closed, self-maintaining subsets under a fixed reaction network.
3. Evolutionary/autopoietic automata whose programs change across offspring lineages.
4. Self-modifying computational systems that alter their own executable organization during one run.

The decisive question is: **does any existing model demonstrate one continuing computational individual changing the generative organization that maintains it, with an operational account distinguishing that transition from replacement, reproduction, and branching?**

If yes, we move beyond it. If no, we define a minimal formal model and try to break the continuity claim before writing a full implementation.
