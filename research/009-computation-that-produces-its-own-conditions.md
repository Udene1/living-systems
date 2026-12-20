# Milestone 009 — Computation that produces its own conditions

**Status:** Candidate direction; prior-art examination in progress  
**Date:** 2026-12-20

## 1. Why we are changing direction

The previous line examined whether a system can revise the mechanisms by which it evaluates and authorizes its own changes. The executable dependency-defeater benchmark is preserved on the separate branch `experiment/dependency-defeater-benchmark`. It remains useful experimental work, but it is not the invention.

Two adjacent directions were examined before selecting this candidate:

- **Reason-based agency and justifiability.** Existing work already distinguishes motivating, explanatory, and normative reasons; proposes reason-giving AI; develops reasons-based artificial agents; and debates whether AI decisions need explanation or justification. Faroldi (2025/2026) explicitly proposes reasons-based artificial agents and identifies learning reasons rather than inserting them externally as future work. Babic, Cohen, and Savulescu (2026) directly examine AI justifiability and argue that normative justification is not the same as explaining a model's internal operation. This is important prior art, not a fresh direction for this project.
- **Changing norms and conceptual vocabularies.** Normative multi-agent systems already study norm synthesis, recognition, adaptation, emergence, and revision. Runtime ontology evolution already studies adding concepts and updating representations as environments change. Merely allowing a system to invent categories or revise rules would not distinguish our work.

Sources:
- Alvarez, *Reasons for Action: Justification, Motivation, Explanation*, Stanford Encyclopedia of Philosophy (revised 2024): https://plato.stanford.edu/entries/reasons-just-vs-expl/
- Baum et al., *From Responsibility to Reason-Giving Explainable Artificial Intelligence* (2022): https://doi.org/10.1007/s13347-022-00510-w
- Faroldi, *Reasons-based artificial agents* (published 2025; journal volume 2026): https://doi.org/10.1007/s43681-025-00932-0
- Babic, Cohen & Savulescu, *Justifiability and AI: putting explainability in its place* (2026): https://doi.org/10.1007/s00146-026-03030-9
- Huang et al., *Normative Multi-Agent Systems: The Dynamic Generalization* (IJCAI 2016): https://www.ijcai.org/proceedings/2016/163
- Seidita, Mosca & Chella, *A Methodological Framework for Runtime Ontology Evolution in Dynamic Environments* (2026): https://doi.org/10.3390/app16073494

The candidate below returns to the original ambition: not simply changing a program, model, ontology, goal, or rule, but examining whether the computational organization itself can be maintained through its own activity.

## 2. The candidate question

> Can a computational process carry out useful information processing while its ongoing operations also produce, repair, replace, and reorganize the components and relations required for that information processing to continue?

This is deliberately narrower than claiming that software can be alive. It asks whether self-production and computation can be made mutually constitutive in a concrete computational model.

A program that edits its source code is not sufficient. A system that makes a copy of itself from a fixed blueprint is not sufficient. A simulated cell that maintains a boundary but performs no independently specified computational task is not sufficient.

The target would need to couple at least two activities:

1. **Task computation:** transforming information, maintaining a working process, or producing a result.
2. **Organizational production:** generating and maintaining the components, channels, and relations that make task computation possible.

The central question is whether these activities can be coupled so that the system's organization is continually regenerated through its own operations, rather than merely restored by an external controller or copied from a complete fixed description.

## 3. Prior art: this is not an empty field

### 3.1 Computational autopoiesis

Varela, Maturana, and Uribe's 1974 computational model represented a minimal cell-like organization in a discrete computational medium. Components interact and transform; a boundary is maintained and repaired through processes inside the modeled entity.

Barry McMullin's *30 Years of Computational Autopoiesis: A Review* (2004) traces subsequent models and exposes important limitations. The review discusses the difficulty of integrating self-maintenance, boundary production, component turnover, growth, and reproduction. It also records methodological problems in reproducing and interpreting the original model.

This is directly relevant prior art. We cannot claim to have invented computational self-production.

Source: McMullin (2004), *Artificial Life* 10(3): https://www.eeng.dcu.ie/~alife/bmcm-alj-2004/html-single/

### 3.2 Autopoietic computing

Briscoe and Dini's *Towards Autopoietic Computing* (2010 preprint; published in a 2012 collection) explicitly asks how autopoiesis relates to computation and proposes a longer-term programme for a formal theory of autopoietic computing.

The paper is conceptual. Its existence means that the phrase and broad ambition of autopoietic computing are already established. A new project cannot claim novelty merely by proposing that computers should be self-producing.

Source: https://doi.org/10.1007/978-3-642-14859-0_16

### 3.3 Recent artificial autopoietic models

Lawrence and Nehaniv (2024) use Boid-like interacting components to construct an artificial autopoietic organization. Their model explores boundary formation, self-maintenance, self-production, and assimilation of external components.

This is a concrete computational model, not just an analogy. It makes a broad claim of artificial self-production harder to defend as novel.

Source: https://doi.org/10.1016/j.biosystems.2024.105245

### 3.4 Self-construction in software

Rodriguez-Cardenas, Nader Palacio, and Poshyvanyk (2026) propose an autopoietic software architecture, Psi-Arch, in which a software system uses a reasoning unit and construction machinery to produce an improved replica of itself. The paper is a position/proposal, not a demonstrated general self-producing software system. Its proposed architecture still includes an instruction tape describing how to reconstruct the architecture.

This distinction matters: generating a new replica from a description is different from continuously regenerating the organization through the operation of the organization itself.

Source: https://arxiv.org/abs/2604.13934

## 4. The possible gap is a coupling problem, not a self-modification problem

The existing work suggests several distinct capabilities that should not be conflated:

| Capability | What it demonstrates | What it does not establish by itself |
|---|---|---|
| Self-repair | Damaged components can be restored | The system produces the repair machinery |
| Self-replication | A copy can be constructed | The running organization maintains itself through ongoing production |
| Self-modification | Rules or code can change | The organization that enables computation is self-produced |
| Autopoietic model | A modeled unity produces and maintains its components and boundary | General-purpose or task-directed computation is integrated with that production |
| Self-constructing software | A system can generate a successor architecture | The successor is continuously constituted by the same ongoing organization |

A possible research target lies at the intersection: a computational entity whose task-performing operations participate in the production and maintenance of the organization that enables those operations.

This is only a candidate gap. The 2024 artificial autopoietic model and earlier computational-autopoiesis literature may already cover more of this intersection than the abstracts reveal. The full models and their operational definitions must be examined before any novelty claim.

## 5. A minimal discriminating experiment

Before building a large system, define a small artificial world with:

- components that perform information transformations;
- channels through which components exchange signals and resources;
- local processes that produce, repair, or replace components;
- a boundary or membership mechanism distinguishing the computational entity from its environment;
- an external resource supply, because self-production does not imply material independence;
- a simple task whose successful execution can be measured independently of self-maintenance.

The model should be tested under controlled perturbations:

1. Remove a component needed for task execution.
2. Damage a channel needed for component production.
3. Remove a component involved in boundary maintenance.
4. Reduce an external resource.
5. Introduce a task demand that requires a new component or relation.
6. Disable the production process while leaving task components intact.
7. Disable task processing while leaving production processes intact.

The last two are especially important. They test whether task computation and organizational production are genuinely coupled or merely two independent subsystems placed in the same simulation.

### Baselines

Compare against:

- a conventional modular system with external repair;
- a self-replicating system reconstructed from a fixed description;
- an established computational-autopoiesis model;
- a hybrid that combines task computation with a separate self-maintenance controller.

All systems should receive comparable resources and perturbations.

### Measurements

- task performance before, during, and after perturbation;
- survival of the production network;
- proportion of required components regenerated internally;
- dependence on external repair or a complete reconstruction blueprint;
- boundary integrity and changes in system membership;
- resource cost;
- whether task performance and self-maintenance remain coupled;
- whether a purportedly continuous entity is actually replaced by a successor.

A system that survives only because an external controller reconstructs it has not demonstrated the target. A system that maintains a boundary but cannot perform the independent task has not demonstrated the target either.

## 6. Failure conditions

We should reject or substantially revise this direction if:

- the proposed coupling reduces to an ordinary self-healing architecture plus a task module;
- an established computational-autopoiesis model already demonstrates the same coupling;
- all apparent self-production depends on a fixed, comprehensive blueprint that performs the substantive organizational work;
- the system cannot distinguish ongoing maintenance of one organization from destruction and replacement by a copy;
- the task is so trivial that its performance adds no meaningful computational requirement;
- the claimed autonomy disappears when the external controller or hidden designer-specified repair pathway is removed.

We should also avoid claiming biological life, consciousness, beliefs, desires, or moral agency from success in this experiment.

## 7. Current decision

This is the strongest direction to investigate next because it returns to the project's original ambition and moves away from a narrow assurance-engineering problem.

It is not yet a new paradigm, and it may turn out that computational autopoiesis has already answered the question in substance. That possibility is precisely why the next step is a direct comparison of the actual models, not another abstract framework or a large implementation.

**Next research task:** reconstruct the minimal computational-autopoiesis model and the Lawrence–Nehaniv 2024 model at the level of their actual state variables, production rules, boundary mechanisms, and task capabilities. Then identify whether either already satisfies the proposed coupling test. If one does, we must move beyond it or abandon this candidate.
