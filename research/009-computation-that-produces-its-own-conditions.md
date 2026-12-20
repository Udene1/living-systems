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


## 8. Model-level examination: what the 2024 Boid system actually does

The Lawrence–Nehaniv paper is available in full text, and its source code is public:
- Paper: https://doi.org/10.1016/j.biosystems.2024.105245
- Code: https://github.com/s-lawrence/autopoiesis

The model has a relatively clear organization:

- **Boundary:** Boid-like components, each with a finite health value and local movement rules.
- **Internal catalytic/metabolic component:** consumes external resource objects after contact.
- **Production:** metabolizing one external object produces three new boundary Boids; the internal metabolic component grows with the boundary population.
- **Boundary dynamics:** cohesion, separation, pursuit, and circular-conformity rules maintain the aggregate structure.
- **Decay:** boundary components lose health and disappear.
- **Reproduction:** once the boundary count crosses a threshold, a global application routine splits the Boids between two unities.
- **Environment:** external resource objects are generated by the simulation when the global supply becomes low.

This is more than a decorative swarm: resource assimilation, boundary production, decay, and structural maintenance are connected in a feedback loop.

But it does not yet demonstrate the proposed task-computation coupling:

1. The internal process metabolizes resource and generates more boundary components. There is no separately specified information-processing task with a defined input/output semantics.
2. The model is homeostatic: the authors explicitly exclude the more demanding accommodation process in which the autopoietic network itself changes to integrate previously unprocessable environmental factors.
3. The initial organization is assumed. The paper acknowledges that initial components are not spontaneously generated.
4. Some important controls remain external. The authors explicitly identify the reproduction cycle, thresholds, and decay-rate parameters as imposed, and the catalyst is initially provided.
5. In the public code, the application loop seeds initial Boids, toggles pursuit globally, checks the reproduction threshold, and creates the new Unity object. These are part of the simulation's external orchestration rather than demonstrated internal production processes.

The authors themselves conclude that the model does not qualify as artificial life, while arguing that it demonstrates the contribution of Boid aggregation to autopoietic organization. We should respect that qualification rather than claim the model is incomplete in ways its authors did not acknowledge.

### What this model already establishes

- An artificial unity can maintain a dynamically changing boundary through distributed local component behavior.
- Resource assimilation can be coupled to boundary production.
- Component decay and population growth can coexist in a simulated self-maintenance cycle.
- Reproduction can produce successor unities, although the reproduction operation in this implementation is externally triggered.

### What it does not establish

- A nontrivial computational task performed by the same production network.
- A system that changes the network of processes by which it metabolizes or processes unfamiliar inputs.
- A system that internally produces every mechanism required for its continued task computation.
- A system whose reproduction, initialization, and critical parameter adjustment are all endogenous.

This distinction is not a criticism of the paper's stated aim. It identifies the exact boundary between its demonstrated result and our proposed experiment.

## 9. A second collision: autopoietic automata and computational universality

There is another direct prior-art result that must not be overlooked.

Wiedermann and colleagues' *Autopoietic automata: Complexity issues in offspring-producing evolving processes* (2007) defines a formal model of finite-state transducers whose programs can themselves be processed. An automaton can generate offspring controlled by modified versions of the parent's program. The authors prove that lineages of these automata have the computational power of interactive nondeterministic Turing machines, and that sustainable evolution for arbitrary automata and inputs is undecidable.

Source: https://doi.org/10.1016/j.tcs.2007.04.010

This is computational universality associated with evolving, offspring-producing lineages. It is not the same demonstrated property as the Varela-style production of an individual unity's components and boundary. The shared term "autopoietic" must not obscure the different formal objects.

Von Neumann's cellular automata also combine universal computation and self-reproduction, but through a universal constructor, a description tape, and a construction process. Cellular automata such as Conway's Life are independently known to support universal computation. These results prevent any claim that self-reproduction plus general computation is new.

Sources:
- von Neumann, *Theory of Self-Reproducing Automata*: https://tilde.ini.uzh.ch/users/fin/public_html/vNeumann66.pdf
- Langton, *Self-Reproduction in Cellular Automata* (1984): https://doi.org/10.1016/0167-2789(84)90256-2
- Stanford Encyclopedia of Philosophy, *Cellular Automata*: https://plato.stanford.edu/entries/cellular-automata/

## 10. Sharpened candidate: one organization, two inseparable functions

The candidate is now narrower:

> Can a single computational organization perform a nontrivial information-processing task while the same network of interactions continually produces and maintains the components and relations required for that task—and can it reorganize that network when its existing processes cannot handle a new class of input?

This is not a claim that the system must be Turing-universal. Universality is a possible later question, not a starting requirement.

The key distinctions are:

- **Attached computation:** an ordinary processor is placed inside a self-maintaining shell. This is not enough.
- **Maintained computation:** an autopoietic process supplies resources or repairs to a separate processor. This is not enough by itself.
- **Constitutive computation:** the information-processing network is itself part of the production network, and the production network is part of the information-processing organization.
- **Reorganization:** a new input class cannot be processed by the current organization; the system must generate or acquire a new process or relation, then determine whether the resulting organization remains viable.

The first three are architectural distinctions to operationalize. The fourth is a more demanding capability and should not be smuggled into the initial experiment.

### Revised first experiment

Start with a minimal finite input/output task, not an arbitrary universal computer.

For example, the environment supplies short symbol sequences. The entity must transform each sequence according to a defined rule and emit a result. Its production network must also maintain the boundary and the components carrying out the transformation.

Compare four implementations under identical resource budgets and perturbations:

1. **Detached processor:** conventional task processor with external repair.
2. **Maintained processor:** task processor inside a self-maintaining unity, but with separate production and computation networks.
3. **Coupled processor:** task transformations and component production share a network of reactions/processes.
4. **Coupled, reorganizable processor:** same as (3), but it can construct a new internal process when a deliberately introduced input class cannot be handled by the current network.

Perturbations should remove or degrade components that are:
- task-critical only;
- maintenance-critical only;
- shared by both functions;
- responsible for connecting the internal network to the boundary.

Measure task correctness, sustained operation, recovery after component loss, amount of external repair, resource efficiency, and whether newly added processes become part of the production network rather than remaining attached tools.

The crucial negative result would be that implementation (3) offers no meaningful advantage over (2), or that the coupling makes both computation and maintenance less robust. If so, the proposed coupling may be an unnecessary complication rather than a new design principle.

## 11. Revised verdict after examining chemical computing

The proposed coupling of self-maintenance and task computation is not a defensible novelty claim.

Direct prior art includes:

- Dittrich and Matsumaru (2007): chemical computation as movement between closed, self-maintaining organizations, including Boolean logic.
- Heylighen and Busseniers (2023): explicit reaction-network models of autopoiesis and cognition.
- Kriukov, Huskens, and Wong (2024): programmable autocatalytic chemical reaction networks with Boolean and mathematical-function outputs.
- Chemical Organization Theory: formal analysis of closed, self-maintaining reaction networks and transitions among organizations.

These works do not all demonstrate the same thing, and their meanings of "organization" differ. But together they defeat the broad claim that coupling computation with self-maintaining reaction networks is a new direction.

Sources:
- https://users.fmi.uni-jena.de/~dittrich/p/DM2007his.pdf
- https://doi.org/10.1016/j.biosystems.2023.104937
- https://doi.org/10.1038/s41467-024-52649-z
- https://doi.org/10.3390/systems12040111

The model-level examination remains useful: it established what the 2024 Boid model does and does not demonstrate, and exposed the need to distinguish autopoietic organization from Chemical Organization Theory's closed subsets of species.

**Decision:** do not build the proposed coupled processor as the project's central invention. Preserve this milestone as a prior-art investigation.

The next candidate is recorded separately in [Milestone 010 — Continuity across organizational regimes](010-continuity-across-organizational-regimes.md). Its question is whether one continuing computational individual can change the generative organization that maintains it, rather than merely change its structure or produce a successor.

No novelty claim is made. The next task is to compare existing models' actual transition semantics and determine whether this problem has already been solved.
