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


## 8. Open-ended evolution: a closer examination

Open-ended evolution (OEE) is not a synonym for an algorithm that runs indefinitely or generates many different outputs. The literature uses multiple definitions, including perpetual novelty, unbounded evolution, increasing complexity, and the emergence of new organizational levels. These definitions are not interchangeable.

Sources:
- Banzhaf et al. (2016), *Defining and simulating open-ended novelty: requirements, guidelines, and challenges*. Theory in Biosciences, 135, 131–161. https://doi.org/10.1007/s12064-016-0229-7
- Taylor (2015), *Requirements for Open-Ended Evolution in Natural and Artificial Systems*. https://www.tim-taylor.com/papers/taylor2015requirements.html

### 8.1 Three forms of evolutionary openness

The framework in *Evolutionary Innovations and Where to Find Them* distinguishes:

- **Exploratory open-endedness:** continued discovery within an existing domain of behaviours.
- **Expansive open-endedness:** the system expands into new domains of behaviour.
- **Transformational open-endedness:** the system changes the underlying building blocks or compositional organization that make new domains possible.

The paper formalizes the roles of phenotype generation, evaluation, and reproduction with variation, and examines how intrinsic/extrinsic implementations and interactions between these processes affect openness. It emphasizes multiple behavioural domains, bridges between domains, and non-additive compositional systems as possible contributors to the more demanding forms.

Source:
- Packard et al. (2019), *Evolutionary Innovations and Where to Find Them: Routes to Open-Ended Evolution in Natural and Artificial Systems*. Artificial Life, 25(2), 93–104. https://doi.org/10.1162/artl_a_00279

This distinction is useful for our question. A system can discover many configurations without changing the space of configurations it can express. It can also acquire a new domain of behaviour without changing the deeper organization that generates and evaluates behaviour. Transformational openness asks whether that deeper organization can itself change.

### 8.2 Computational models can exhibit constructive novelty

The review *Modelling the evolution of novelty* distinguishes between:

- **Between-level novelty:** new mechanisms evolve for translating information between already represented organizational levels.
- **Constructive novelty:** interactions among existing building blocks produce a new level of organization, opening a new space of possible innovations.

The review discusses computational evo-devo models in which new developmental mechanisms evolve, and models in which selection on other traits can produce a new organizational level, such as multicellularity-like transitions.

Source:
- *Modelling the evolution of novelty: a review* (2022), Essays in Biochemistry, 66(6), 727–737. https://doi.org/10.1042/EBC20220016

This is stronger than merely recombining a fixed list of finished components. The organization that makes later possibilities available can itself be an evolutionary outcome.

**Limit:** these are models of evolutionary processes and populations, not demonstrations that one autonomous computational individual recognizes its organizational inadequacy, deliberately constructs a replacement organization, and maintains its own continuity through the transition. They establish mechanisms worth studying, not the complete capability we are investigating.

### 8.3 Rule-changing cellular automata provide a different kind of precedent

A 2017 study formalizes open-ended evolution in dynamical systems using two features:
- unbounded evolution, defined through non-repeating patterns within the expected Poincaré recurrence time of an isolated system;
- innovation, defined as trajectories not observed in isolated systems.

The authors examine cellular automata whose update rules vary over time. State-dependent rule dynamics performed better than alternative mechanisms in their experiments and were the only candidate in that study to produce scalable open-ended behaviour.

Sources:
- *Formal Definitions of Unbounded Evolution and Innovation Reveal Universal Mechanisms for Open-Ended Evolution in Dynamical Systems* (2017), Scientific Reports, 7, 1677. https://doi.org/10.1038/s41598-017-00810-8

This is relevant because the dynamics are not simply fixed while states evolve; the rules themselves vary in response to the evolving system.

**Limit:** the result is relative to the authors' formal definitions, models, and experiments. A rule-changing cellular automaton is not automatically a system that can invent arbitrary new computational organizations. It does, however, challenge any overly simple claim that changing the rules of evolution is outside computational modelling.

### 8.4 Evolutionary computation still has identifiable limits

Miikkulainen and Forrest compare evolutionary computation with biological evolution across open-endedness, major organizational transitions, neutrality and drift, multi-objectivity, genotype-phenotype mappings, and co-evolution.

They identify three important divergences in typical evolutionary computation:
- relatively small populations and strong selection;
- direct genotype-to-phenotype mappings;
- failure to achieve major organizational transitions.

Source:
- Miikkulainen, R. & Forrest, S. (2021), *A biological perspective on evolutionary computation*. Nature Machine Intelligence, 3, 9–15. https://doi.org/10.1038/s42256-020-00278-8

This supports a cautious conclusion: evolutionary algorithms can discover creative and useful solutions, but their success on optimization tasks should not be mistaken for reproducing the organizational transitions seen in biological evolution.

### 8.5 Measuring open-endedness is itself difficult

Stepney and Hickinbotham argue that a genuinely open-ended system may eventually move outside the model of behaviour used to measure it. A fixed metric can therefore miss the very novelty it was intended to detect.

They examine long experimental runs of spatial Stringmol automata chemistry. The runs show innovative behaviours, including responses in a parasite arms race. Their conclusion is that analysis should begin with general measures and then develop system-specific measures to understand particular innovations.

Source:
- Stepney, S. & Hickinbotham, S. (2024), *On the Open-Endedness of Detecting Open-Endedness*. Artificial Life, 30(3), 390–416. https://doi.org/10.1162/artl_a_00399

This creates a methodological warning for our project: we cannot define a narrow catalogue of possible organizational changes and then claim that everything outside it is impossible. But neither can we call every surprising output evidence of open-endedness.

## 9. The central distinction: evolutionary population versus continuing individual

The strongest examples above concern populations, lineages, ecological interactions, or dynamical systems. Our central question concerns a computational system that can participate in producing and revising the organization through which it operates.

These are connected but different units of analysis:

- A population can evolve new organizational forms even if no individual can reorganize itself.
- An individual system can reconfigure itself using mechanisms that evolution has already supplied.
- A lineage can preserve and accumulate innovations across generations even when each individual has limited capacity for self-change.
- A system might generate a successor organization, but whether that is its own continued operation or reproduction of a successor returns us to the identity question in Milestone 007.

We must not transfer claims between these levels without argument.

## 10. Revised assessment

The literature has established more than simple search over fixed configurations:

- Evolutionary models can produce new developmental mechanisms.
- Some models exhibit constructive novelty and the emergence of new organizational levels.
- Dynamical systems can be studied in which their governing rules change over time.
- Open-ended evolution research distinguishes exploration, expansion, and transformation.
- Measuring open-endedness is difficult because the system may outgrow the model used to observe it.

But the literature examined here does not yet establish the complete target:

> One continuing computational individual recognizes that its current organizational repertoire is inadequate, generates a genuinely new organizational regime, evaluates and establishes it, and preserves the continuity of its operation through that transition.

This is not a claim that no such work exists. It is the current boundary of the evidence reviewed.

## 11. Next investigation: mechanisms that generate organization

The next step should not be another general survey of open-ended evolution. Examine concrete mechanisms that can produce new organization:

1. **Artificial chemistries and Tierra/Avida-like systems:** what new entities, interactions, and ecological relationships actually arise?
2. **Evolvable developmental systems:** can the process that constructs an organism change, or only the parameters and contents it processes?
3. **Autocatalytic networks and organizational closure:** under what conditions do networks generate and maintain the components and constraints that sustain the network?
4. **Program synthesis and meta-programming:** can a system alter its own generative representation, search procedure, and evaluator, or are these bounded by a fixed meta-level?
5. **Major evolutionary transitions:** what mechanisms allow formerly independent entities to become a higher-level individual with new forms of coordination and reproduction?

For each, identify the unit that changes, the mechanism that produces change, what remains fixed, and whether continuity belongs to an individual, a lineage, or a population.

Do not infer that biological emergence supplies a ready-made software architecture. The purpose is to discover which generative mechanisms are computationally meaningful and which depend on biological conditions that have no established computational analogue.
