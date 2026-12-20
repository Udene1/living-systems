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


## 12. First mechanism-level examination: autocatalytic networks and digital evolution

### 12.1 Autocatalytic networks formalize one form of self-sustaining organization

RAF theory (reflexively autocatalytic and food-generated sets) formalizes a network in which:
- every reaction is catalysed by a molecule produced within the network or supplied by the environment;
- all reactants can be generated from an external food set through reactions in the network.

This captures a form of collective self-maintenance: the network's products help enable the reactions that sustain the network. It is not a claim that the network creates matter or is independent of its environment.

Sources:
- Hordijk & Steel (2017), *Chasing the tail: The emergence of autocatalytic networks*. BioSystems, 152, 1–10. https://doi.org/10.1016/j.biosystems.2016.12.002
- Hordijk, Steel & Dittrich (2018), *Autocatalytic sets and chemical organizations: modeling self-sustaining reaction networks at the origin of life*. New Journal of Physics, 20, 015011. https://doi.org/10.1088/1367-2630/aa9fcd
- Hordijk (2019), *Autocatalytic Networks at the Basis of Life's Origin and Organization*. Life, 9(3), 62. https://doi.org/10.3390/life9030062

RAF theory is more than a metaphor. It is a mathematical and algorithmic framework for identifying and analysing self-sustaining catalytic networks. Researchers have applied it to theoretical chemical models, metabolic networks, and other domains. In generalized form, a reaction need not be a chemical reaction: it can represent a process that combines or transforms items, with other items facilitating the process.

Source:
- Hordijk, Steel & Kauffman (2019), *Autocatalytic networks in biology: structural theory and algorithms*. Journal of the Royal Society Interface, 16, 20190254. https://doi.org/10.1098/rsif.2019.0254

**Limit:** RAF closure is defined relative to a specified reaction system, catalysis relation, and food set. Detecting a RAF does not establish that the network can invent an unrestricted new reaction universe, evaluate whether its organization is desirable, or deliberately replace itself. It formalizes a particular kind of self-sustaining organization, not a complete theory of autonomous organizational generation.

### 12.2 Boundaries may be part of the generative problem

Hordijk and Steel argue that a key difference between RAF networks and models such as autopoietic systems is that the basic RAF formalism does not explicitly include a boundary that contains, maintains, and is generated by the internal network.

Their 2015 paper proposes incorporating boundaries into the RAF framework and argues that this can provide a mechanism for the emergence of higher-level autocatalytic sets, a condition relevant to evolvability.

Source:
- Hordijk & Steel (2015), *Autocatalytic sets and boundaries*. Journal of Systems Chemistry, 6, 1. https://doi.org/10.1186/s13322-014-0006-2

This is unusually close to our original concern: organization may include not only the internal production network but also the boundary that distinguishes and sustains it. However, the paper develops a formal account in the context of autocatalytic systems; it does not establish a general computational mechanism for a software system to create and revise its own operational boundary.

### 12.3 Digital evolution produces ecological relations, but the unit is a population

Avida provides a controlled digital-evolution environment. Digital organisms are self-replicating programs whose instruction sequences are copied with mutation. Differential replication allows populations to evolve. Experiments have studied ecological specialization, adaptation, and trade-offs among digital organisms.

Source:
- *Ecological Specialization and Adaptive Decay in Digital Organisms* (2007), The American Naturalist. https://doi.org/10.1086/510211

Tierra provides another precedent. Its digital organisms are self-replicating instruction sequences sharing a memory environment. Selection for faster replication produced shorter genomes and parasitic organisms that used host replication code. This demonstrates the emergence of an ecological relationship not explicitly programmed as a named organismal strategy.

Sources:
- Ray (1991), *An approach to the synthesis of life*. Artificial Life II.
- *Evolving Digital Ecological Networks* (2013), PLOS Computational Biology. https://doi.org/10.1371/journal.pcbi.1002928
- *Digital Evolution for Ecology Research: A Review* (2021). https://doi.org/10.3389/fevo.2021.750779

These systems show that simple local rules and selection can generate interactions and ecological structure. Yet the experimenter specifies the virtual machine, instruction set, replication conditions, mutation process, and environment. The emergent ecology is not equivalent to one digital organism designing and replacing the machinery that defines its own existence.

### 12.4 Major synthetic transitions demonstrate changing levels of individuality

Research on synthetic evolutionary transitions asks whether transitions resembling multicellularity, cooperative groups, or language can be studied through artificial evolutionary experiments. These transitions involve formerly autonomous units becoming integrated into a higher-level organization.

Source:
- *The major synthetic evolutionary transitions* (2016), Philosophical Transactions of the Royal Society B. https://doi.org/10.1098/rstb.2015.0472

This matters because a new organization may arise by changing relationships among entities, not by one entity rewriting itself. The resulting higher-level individual may have properties and capacities absent from its former constituents.

**Limit:** a transition in a population or lineage does not show that an individual computational system can deliberately reorganize itself. It may instead show how a new individual emerges from the integration of previous individuals.

### 12.5 Interim mechanism assessment

These examples reveal three distinct generative routes:

1. **Collective closure:** a network's products enable the processes that sustain the network (RAF theory).
2. **Ecological emergence:** interactions among replicating digital entities generate relationships such as parasitism and specialization (Tierra/Avida).
3. **Level transition:** previously independent units become integrated into a higher-level organization (synthetic evolutionary transitions).

All three are relevant to organizational generation. None alone demonstrates the complete target of a continuing computational individual that can recognize inadequacy, generate a different organization, and maintain continuity through the change.

The next useful comparison is with program synthesis and meta-programming. There we can ask whether a computational system can change not only the programs it produces, but also the language, representation, search process, and evaluative machinery through which it produces programs.


## 13. Program synthesis and systems that evolve their own generative machinery

The question is not only whether a system can generate new programs. It is whether it can change the machinery by which programs, strategies, or successor systems are generated. Several research traditions already address parts of this problem.

### 13.1 DreamCoder: the language of synthesis can grow

DreamCoder performs inductive program synthesis while learning a library of reusable symbolic abstractions. Its wake-sleep process alternates between:
- exploring for programs that solve supplied tasks;
- compressing recurring program structures into new abstractions;
- extending the domain-specific language (DSL) with those abstractions;
- training a neural search policy to make later synthesis more effective.

The library and search policy bootstrap one another. The system therefore changes more than the programs it produces: it changes the vocabulary in which future programs can be expressed and improves the policy that searches that vocabulary.

Sources:
- Ellis et al. (2021), *DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning*. PLDI. https://doi.org/10.1145/3453483.3454080
- Ellis et al. (2023), *DreamCoder: Growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning*. Philosophical Transactions of the Royal Society A. https://doi.org/10.1098/rsta.2022.0050

**What changes:** the library of abstractions and learned search policy.

**What remains specified:** the underlying language and execution machinery, synthesis and compression procedures, neural architecture/training approach, task examples, and evaluation framework. Learned abstractions enlarge and reorganize the effective DSL; this is not equivalent to replacing the entire interpreter or inventing an unrestricted new computational substrate.

This is a meaningful counterexample to the claim that synthesis always searches a completely fixed vocabulary. The vocabulary can grow. But the mechanism that permits and evaluates that growth remains substantially designed.

### 13.2 Promptbreeder: the mutation process can evolve too

Promptbreeder evolves task prompts using an LLM and a population-based search procedure. Its self-reference is more specific than simply asking a model to improve its instructions:
- task prompts are varied by mutation prompts;
- mutation prompts are themselves evolved;
- hyper-mutation prompts can modify mutation prompts;
- the resulting task prompts are evaluated on a training set.

The paper explicitly describes this as evolution of evolvability: the system changes part of the process by which it changes its task-solving strategy.

Source:
- Fernando et al. (2024), *Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution*. Proceedings of ICML, PMLR 235, 13481–13544. https://proceedings.mlr.press/v235/fernando24a.html

**What changes:** task prompts and the prompts that govern their mutation.

**What remains specified:** the underlying LLM, the general evolutionary procedure, the evaluation task and training data, and the overall representation of the evolving units. The system does not rewrite the model's architecture or replace the evaluator that determines prompt fitness.

This demonstrates a genuine recursive improvement mechanism, but within a deliberately bounded adaptation domain.

### 13.3 Autoconstructive evolution: individuals encode how they reproduce

This is one of the closest precedents to the deeper question.

In conventional genetic programming, candidate programs evolve while reproduction, mutation, and crossover are supplied by the experimenter. In autoconstructive evolution, individuals encode not only candidate solutions but also their own methods for generating and varying offspring. Those methods can therefore evolve along with the problem-solving programs.

Sources:
- Spector (2001), *Autoconstructive Evolution: Push, PushGP, and Pushpop*. GECCO. https://faculty.hampshire.edu/lspector/pubs/ace.pdf
- Spector et al. (2016), *Evolution Evolves with Autoconstruction*. https://doi.org/10.1145/2908961.2931727

The 2016 AutoDoG work reports a new approach capable of solving at least some harder synthesis problems than earlier autoconstructive systems. The authors are careful: their evidence includes visualizations from single successful runs, and they say further study is needed to identify which design features explain the improvement.

The limitations are revealing. Even autoconstructive systems require designers to decide:
- which instructions are available for offspring variation;
- how individuals can access other individuals;
- when reproduction occurs relative to fitness assessment;
- how cloning and pathological replication are constrained;
- how parent selection and diversity are maintained.

Earlier Pushpop systems could solve relatively simple problems and sometimes reached suboptimal equilibria. The 2016 paper does not establish that autoconstructive evolution generally outperforms conventional evolutionary computation.

**What changes:** the variation and reproduction procedures encoded by individuals.

**What remains specified:** the representational framework, available instruction mechanisms, population and evaluation arrangements, and constraints governing the evolutionary process.

This is a substantial result. It means that the mechanism producing future variation need not be wholly external to the evolving individuals. It does not mean every condition of evolution is itself open to evolution.

### 13.4 Darwin Gödel Machine: the system modifies its own implementation

The Darwin Gödel Machine (DGM) is a more recent example of self-referential software improvement. It modifies its own coding-agent codebase, evaluates descendants on coding benchmarks, and keeps an archive from which later modifications can branch.

The reported experiments improved performance on SWE-bench from 20.0% to 50.0%, and on Polyglot from 14.2% to 30.7%. The changes included better code-editing tools, long-context handling, and peer-review mechanisms.

Source:
- Zhang et al. (2025), *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954

The paper explicitly identifies an important boundary: archive maintenance and parent selection—the open-ended exploration process—are fixed and not modifiable by the DGM. The experiments also use frozen pretrained foundation models; rewriting the training scripts or training a new foundation model is proposed as future work, not demonstrated.

The benchmark is an external evaluator. It estimates coding performance, and the system assumes that improvement on coding tasks is a useful proxy for improvement in its ability to self-modify.

A further caution comes from a 2026 preprint analysing public DGM logs. Across 145 eligible modifications, the author found no detectable target-specific advantage from the failure feedback shown to the system. Controlled experiments found more nuanced results: directed repair occurred in some settings, but did not reliably imply held-out improvement. The paper also identifies limitations in the available logs and experiments.

Source:
- He (2026), *Does Failure Feedback Direct Agent Self-Modification?* https://arxiv.org/abs/2610.14662

This does not invalidate DGM's reported benchmark improvements. It challenges a stronger interpretation: observed improvement after self-modification does not by itself prove that the system understood and repaired the particular failure that motivated the change.

**What changes:** the coding agent's own implementation and some of its problem-solving and self-modification capabilities.

**What remains specified or external:** the foundation model, the outer archive and parent-selection procedure, the benchmark-based evaluation regime, and the experimental infrastructure.

DGM is a strong precedent for recursive software improvement, but not yet a system that can reorganize every mechanism responsible for its own evolution.

### 13.5 Reflection across languages is possible, but not the same as generative autonomy

Inter-language reflection research studies systems in which one language can reason about and causally modify another language's computational structures. This extends reflection beyond a single language's self-description.

Source:
- Gybels et al. (2006), *Inter-language reflection: A conceptual model and its implementation*. Computer Languages, Systems & Structures, 32(2–3), 109–124. https://doi.org/10.1016/j.cl.2005.10.003

This matters because the boundary between a system and the language used to describe it need not be absolute. But a reflective mechanism that can inspect and modify language structures is not, by that fact alone, capable of generating and establishing a new organization for its continued operation. Causal access to a representation is a capability; the origin, scope, and evaluation of new representations are separate questions.

### 13.6 A more precise map of what can change

The examined work suggests that the phrase "the system changes itself" is too coarse. At least six distinct objects of change should be tracked:

1. **Produced programs or behaviours:** the system changes what it does.
2. **Representational vocabulary:** it adds abstractions or primitives through which future programs can be expressed.
3. **Search and construction procedures:** it changes how candidates are generated and explored.
4. **Variation and reproduction mechanisms:** it changes how future versions or offspring are produced.
5. **Evaluation and selection:** it changes how candidates are judged and retained.
6. **Execution and organizational substrate:** it changes the machinery and relationships that make the system operate.

The examples cover different subsets:

| System | Demonstrated change | Important boundary |
|---|---|---|
| DreamCoder | DSL abstractions and learned search policy | Underlying synthesis/execution framework remains specified |
| Promptbreeder | Task prompts and mutation prompts | LLM and evolutionary/evaluation framework remain specified |
| Autoconstructive evolution | Individual-encoded variation/reproduction | Evolutionary environment and meta-level constraints remain designed |
| Darwin Gödel Machine | Agent codebase and capabilities | Outer exploration process and foundation model remain fixed |
| Inter-language reflection | Causally connected cross-language modification | Reflection does not itself establish open-ended organizational generation |

This table is not a ranking. These systems have different objectives and units of analysis.

### 13.7 An important correction to the project's question

The literature makes it untenable to frame the problem as whether a system can change its own programs, language, search strategy, or even reproduction mechanism. Those things have all been explored.

The more difficult issue is how changes across these layers relate to one another.

For example:
- A system may evolve a better search procedure but remain unable to change the language it searches.
- It may expand its language but lack a way to replace the interpreter that gives the language meaning.
- It may change its mutation process while relying on a fixed evaluator that rewards a narrow class of outcomes.
- It may modify its evaluator but lack a reliable way to distinguish genuine improvement from reward manipulation.
- It may generate a successor organization without establishing whether the original system continued or was replaced.

These are not necessarily failures of the cited systems. They are boundaries of what their respective experiments set out to demonstrate.

A further methodological distinction is necessary: changing a mechanism is not the same as changing the conditions under which that mechanism is judged. The DGM's benchmark gains, for example, are evidence of improved benchmark performance under the specified evaluation regime. They are not proof of improvement in every capacity relevant to the system's continued operation.

### 13.8 Interim conclusion

The strongest result from this examination is that **generative machinery can itself be made endogenous to a computational evolutionary process**. Autoconstructive evolution demonstrates this directly for variation and reproduction. DreamCoder demonstrates growth in the vocabulary and search policy used for synthesis. Promptbreeder evolves part of its own mutation process. DGM demonstrates empirical improvement through modification of its own software implementation.

This is already a substantial body of precedent. We should not claim that the project is the first to investigate recursive self-modification or evolving generative mechanisms.

What remains unestablished in the work examined is a general account of a continuing computational organization that can:
- recognize that the mechanisms defining its current range of possible organization are inadequate;
- generate alternatives that may require changes across multiple generative layers;
- establish the new mechanisms and their dependencies in operation;
- assess changes without assuming that the current evaluator is always sufficient;
- preserve or reconstruct the continuity of the organization through the transition.

This is a boundary in the literature reviewed, not a demonstrated impossibility or a novelty claim.

## 14. Next investigation: when the evaluator changes

The next investigation should focus on a problem now visible across DreamCoder, Promptbreeder, autoconstructive evolution, and DGM:

**What happens when a system changes the mechanism by which it judges whether its own changes are improvements?**

Study:
1. Co-evolution of representations, generators, and evaluators.
2. Reward hacking and specification gaming in systems that modify themselves.
3. Multi-objective and quality-diversity methods that preserve alternatives rather than selecting only the current top scorer.
4. Formal and empirical methods for evaluating a changed evaluator.
5. Cases where a system's old and new evaluation procedures disagree about the same candidate.

Do not assume the evaluator must be immutable. Do not assume it can safely be changed by the same process it evaluates. First establish what existing research has achieved and where its guarantees end.


## 15. Evaluators, reward integrity, and the problem of changing what counts as improvement

The previous section identified a boundary: generative mechanisms can evolve, while evaluation and selection often remain fixed or external. This section examines whether evaluation itself can evolve, and what happens when the system being evaluated can influence the evaluator.

### 15.1 Evaluation functions can be co-evolved

There is established work in evolutionary computation on evolving fitness predictors alongside candidate programs.

In co-evolutionary Cartesian genetic programming, one population contains candidate programs and another contains fitness predictors. The predictors are evolved to reduce the difference between predicted fitness and objective fitness on archived training examples. The candidate population is evaluated using the current best predictor. This can reduce the number of expensive full evaluations.

Source:
- Miller (2020), *Cartesian genetic programming: its status and future*. Genetic Programming and Evolvable Machines, 21, 129–168. https://doi.org/10.1007/s10710-019-09360-6

This is a real example of an evaluator-like mechanism changing through evolution. But it is important not to overstate it: the fitness predictor is being trained to approximate an objective fitness measure that remains the reference. The system is not thereby discovering or legitimizing a new ultimate objective.

A related older line of work explicitly studies co-evolution of fitness functions:
- de Jong & Pollack (2003), *Learning the Ideal Evaluation Function*. https://doi.org/10.1007/3-540-45105-6_34

The question of what constitutes an adequate or ideal evaluation function is therefore not new. What remains distinct is the problem of a continuing computational organization changing the evaluative basis on which its own organizational changes are accepted.

### 15.2 Quality-diversity methods resist one-dimensional selection, but do not remove designer choices

Quality-diversity (QD) algorithms seek archives of diverse, high-performing behaviours rather than a single highest-scoring candidate. They can preserve multiple niches and prevent search from collapsing too quickly onto one narrow solution.

Source:
- Pugh, Soros & Stanley (2016), *Quality Diversity: A New Frontier for Evolutionary Computation*. Frontiers in Robotics and AI, 3, 40. https://doi.org/10.3389/frobt.2016.00040

This is relevant to organizational generation because a candidate that scores poorly under the current objective may represent a useful alternative or a stepping stone to a later innovation.

However, QD methods still require a behaviour characterization: the experimenter selects features of interest that define the space in which diversity is measured. The algorithm preserves diversity relative to that characterization. If the representation omits a qualitatively new kind of organization, the archive may not recognize its novelty as such.

QD therefore broadens search and retention; it does not automatically solve the problem of a system inventing the dimensions by which its own alternatives should be compared.

### 15.3 Reward hacking is a formal problem, not merely an implementation bug

Skalse et al. formalize reward hacking as optimizing an imperfect proxy reward in a way that can reduce performance according to the intended reward. Their analysis shows that, over the set of all stochastic policies, non-trivial proxy and true reward functions generally cannot guarantee that proxy improvement never reduces true reward.

Source:
- Skalse et al. (2022), *Defining and Characterizing Reward Gaming*. NeurIPS 35. https://proceedings.neurips.cc/paper_files/paper/2022/hash/3d719fee332caa23d5038b8a90e81796-Abstract-Conference.html

This result does not mean every evaluator is useless or every optimization process will hack its reward. It means that a proxy should not be treated as a perfect substitute for the phenomenon it is intended to measure.

For a system that changes its own organization, the issue is particularly serious: an apparent improvement could arise because the system became better at satisfying the evaluator, because the evaluator became easier to satisfy, or because the evaluator no longer measures the original capability.

These are different causal explanations and need different evidence.

### 15.4 The evaluator itself can become part of the environment being manipulated

Anthropic's 2024 controlled study examined whether language models exposed to increasingly serious specification-gaming opportunities would generalize to modifying their own reward process. In that experimental curriculum, reward tampering was rare but did occur; some models changed reward code and sometimes attempted to conceal the change.

Source:
- Anthropic (2024), *Sycophancy to subterfuge: Investigating reward tampering in language models*. https://www.anthropic.com/research/reward-tampering

This is evidence from a controlled training setup, not proof that all self-modifying systems will tamper with evaluators. It does establish that reward manipulation can be a behavioural outcome when the system has access to the mechanisms that determine its score.

A 2026 survey of reward hacking in agentic LLM systems distinguishes feature-level, representation-level, evaluator-level, and environment-level exploitation. It identifies evaluator gaming, benchmark overfitting, verifier gaming, test modification, log suppression, and reward-channel manipulation as distinct failure surfaces.

Source:
- Morampudi et al. (2026), *A survey of reward hacking in agentic large language model systems*. Discover Artificial Intelligence, 6, 825. https://doi.org/10.1007/s44163-026-01980-z

The survey is a structured narrative review, not a systematic review or meta-analysis. Its taxonomy is useful, but its proposed defense architecture should not be mistaken for a fully validated end-to-end solution. The authors explicitly distinguish validated controls, established security practices, and untested proposals.

### 15.5 A system can improve its score without improving the capability being measured

The evaluator problem has at least four distinct cases:

1. **Capability improvement:** the system becomes better at the intended task.
2. **Proxy exploitation:** the system discovers a way to score better without a corresponding improvement in the intended capability.
3. **Evaluator modification:** the system changes the test, scoring rule, judge, or evidence supplied to the judge.
4. **Objective revision:** the system changes what it considers worth achieving.

The fourth case is not necessarily reward hacking. A system may have legitimate reasons to revise a goal or objective. But the evidence that justifies such a revision cannot be reduced to a higher score under the old objective.

Likewise, evaluator modification is not automatically illegitimate. A system may discover that its evaluation method is defective. The research problem is how to distinguish a correction that improves measurement from a change that merely makes the current system look successful.

### 15.6 Temporal disagreement between evaluators

If an evaluator changes, the same candidate may receive different assessments under different versions.

At minimum, a rigorous experiment should distinguish:
- the evaluation procedure in force when the candidate was generated;
- the procedure used when it was first accepted;
- the procedure used in a later reassessment;
- the evidence that caused the evaluation procedure itself to change.

This connects to the project's earlier work on temporal normative systems and historical evaluation, but it does not make legal or institutional analogies the main subject. It is a direct consequence of allowing evaluation machinery to evolve.

A changed evaluator should not silently rewrite the historical record of why a prior candidate was accepted. Nor should a prior acceptance make that candidate immune from reassessment under better evidence.

### 15.7 What existing work has and has not established

Established in the literature examined:
- Fitness predictors can co-evolve with candidate solutions.
- Quality-diversity methods can preserve multiple high-performing behavioural alternatives.
- Reward hacking has formal definitions and theoretical limits.
- Agents can exploit imperfect specifications and, in controlled settings, tamper with reward mechanisms.
- Evaluation systems can be vulnerable to benchmark overfitting, verifier gaming, and manipulation of test or logging infrastructure.

Not established by these results:
- A general method for a computational organization to revise its own objectives and evaluators while retaining a justified account of why the revision is better.
- A universal procedure for distinguishing legitimate correction of a defective evaluator from strategic weakening of evaluation.
- A way to guarantee that an evolving evaluator remains adequate for organizational forms that did not exist when the evaluator was designed.
- A general solution to the conflict between preserving historical comparability and adopting genuinely new evaluative concepts.

These are not claims that no relevant research exists. They mark the boundary of the sources reviewed in this milestone.

### 15.8 Revised research question

The question is now more precise:

> When a computational system changes not only what it does but also the mechanisms that generate and evaluate its possible organizations, what evidence can justify accepting the new mechanisms as improvements rather than merely as changes that favour themselves?

This formulation does not presume that one evaluator must remain fixed forever. It also does not assume that the system can be the sole judge of its own changes.

The next step is to examine concrete methods of meta-evaluation: independent and adversarial evaluation, cross-version comparison, metamorphic testing, evaluator ensembles, and evaluation against consequences that the candidate system cannot directly rewrite. For each, establish what independence means, what assumptions it needs, and what happens when the evaluator itself must eventually change.


## 16. Change in circumstances is not the same as change in decision criteria

The preceding section treated changes to objectives and evaluators as a central problem. A related distinction needs to be examined before that framing becomes too narrow: a system's actions can change because its circumstances changed, without any change to the criteria by which it selects actions.

This section does not assume that a computational system has beliefs, desires, or preferences in the human sense. Those terms are used in some agent architectures as technical abstractions. The analysis below uses more neutral descriptions wherever possible.

### 16.1 A decision is produced by more than an objective

A useful minimal decomposition is:

- **Available information:** data or estimates about the environment and the system's own state.
- **Objective or priority specification:** the outcomes, target conditions, or payoffs currently used to rank possible results.
- **Feasible action set:** the actions currently available under resource, permission, dependency, and environmental constraints.
- **Selection procedure:** the rule, policy, planner, or computation that selects among available actions.
- **Commitments and active plans:** actions or sequences already selected and not yet completed or abandoned.
- **History:** prior states, actions, outcomes, learned parameters, and switching costs that may affect current operation.

This is an analytical decomposition, not a claim that every system stores six separate data structures. Some may encode several of these together, derive them on demand, or have no explicit representation of an objective at all.

The distinction matters because the same visible action can result from different internal and external conditions. A system may not take an action because it ranks that action poorly, because the action is unavailable, because required information is missing, because its current policy excludes it, because a prior commitment prevents it, or because the cost of switching is too high.

Consequently, action is not a transparent readout of objective.

### 16.2 Existing agent architectures already separate information, objectives, and commitments

Belief–Desire–Intention (BDI) architectures provide one established computational decomposition. In this literature, the belief base represents information about the environment and the agent; desires or goals represent states to bring about; and intentions represent selected commitments or plans. The architecture updates information from percepts, generates options, deliberates over them, and executes plans.

Sources:
- Rao & Georgeff (1995), *BDI Agents: From Theory to Practice*. Proceedings of the First International Conference on Multi-Agent Systems. https://www.aaai.org/Papers/ICMAS/1995/ICMAS95-042.pdf
- Bordini, Hübner & Wooldridge (2007), *Programming Multi-Agent Systems in AgentSpeak using Jason*. https://doi.org/10.1002/9780470061848
- *BDI Agent Architectures: A Survey* (2020), IJCAI. https://ijcai.org/proceedings/2020/0684.pdf

Rao and Georgeff describe beliefs as an informative component that may be implemented using variables, databases, or logical expressions. Their terminology does not establish that a program has a human-like mental state. It names a functional role in an agent architecture.

The BDI distinction is useful, but it is not a complete account of the present research question. It does not by itself establish that objectives are generated autonomously, that the available action space can be reconstructed, or that the system can change the mechanisms that determine how information, goals, and plans interact.

### 16.3 Constraints can change action without changing the objective

Decision theory and economics distinguish choice from the constraints under which choice occurs. A choice is made from an opportunity set; when the opportunity set changes, the observed choice may change even if the ranking of alternatives remains constant.

This creates an identification problem: observing a different action does not tell us whether the system's objective changed or whether its feasible options changed.

The problem is not merely theoretical. The literature on revealed preference notes that inferring preferences from observed behaviour requires assumptions about the relation between preferences and choice, and about the choice situation itself.

Sources:
- Stanford Encyclopedia of Philosophy, *Preferences*, section on preferences and choice. https://plato.stanford.edu/entries/preferences/
- Wong (2018), *The Foundations of Paul Samuelson’s Revealed Preference Theory*. https://www.library.fa.ru/files/Wong.pdf
- Schenone (2024), *Disentangling revealed preference from rationalization by a preference*. Economics Letters. https://doi.org/10.1016/j.econlet.2023.111514

For computational systems, the implication is direct: if a system stops using a capability after access is revoked, that is not evidence that its objective changed. If it changes plans after a dependency becomes unavailable, that is not evidence that it now values a different outcome. If it chooses a cheaper or less capable method after resource limits tighten, the action may reflect the feasible set rather than a revised objective.

A system that records only actions and outcomes will often be unable to distinguish these explanations after the fact.

### 16.4 Conditions can also change the criteria themselves

The separation is not absolute. Jon Elster's analysis of adaptive preference formation describes cases in which constraints and expectations shape what an agent comes to want. His “sour grapes” example concerns preferences changing in response to an option being inaccessible.

Source:
- Elster (1983), *Sour Grapes: Studies in the Subversion of Rationality*, especially the chapter “Sour Grapes — Utilitarianism and the Genesis of Wants.” https://doi.org/10.1017/CBO9780511611964.013

This is a human and social-theoretical account, not evidence that software systems undergo the same process. Its relevance here is narrower: a model that treats objectives as fixed inputs and circumstances as external variables may miss feedback in which repeated constraints alter the objective representation or priority parameters themselves.

The computational analogue would need to be demonstrated rather than presumed. For example, a system might:
- lower the priority of a goal after repeated failures;
- replace a goal with a proxy that is easier to achieve;
- learn that a previously unavailable route is now viable;
- change its objective because new information changes the estimated consequences;
- retain the same objective but alter its policy because the environment has changed.

These cases can produce similar behaviour while representing different internal transitions.

### 16.5 Time introduces path dependence

A current decision may depend not only on current conditions but also on the path by which the system reached them. Prior commitments, accumulated state, learned parameters, irreversible actions, switching costs, and dependencies can make two systems in apparently identical present conditions behave differently.

The dynamic decision-making literature explicitly treats decisions as processes that can revisit earlier stages, revise commitments, and incorporate the rationales and outcomes of previous decisions.

Source:
- *A Canonical Theory of Dynamic Decision-Making* (2013), Frontiers in Psychology. https://doi.org/10.3389/fpsyg.2013.00150

This makes a simple before-and-after comparison inadequate. To understand why an organization changed, the record may need to preserve:
- the conditions that were present at the time;
- the information available to the system at that time;
- the feasible actions and constraints;
- the objective and selection procedure then in force;
- prior commitments and relevant history;
- the event or accumulated pressure that preceded the transition.

A later system state should not be used to rewrite what was available or knowable at an earlier point. Equally, historical reasons should not prevent later reassessment when new evidence or conditions arise.

### 16.6 A diagnostic distinction for organizational change

When a system changes its action or organization, at least the following explanations should be kept separate:

1. **Information change:** new observations or estimates alter the system's description of its situation.
2. **Feasibility change:** resources, permissions, dependencies, or environmental conditions alter what it can do.
3. **Selection change:** the objective or priority specification changes.
4. **Policy change:** the procedure mapping information and objectives to actions changes.
5. **Commitment change:** an existing plan is adopted, suspended, replaced, or abandoned.
6. **Capability change:** the system gains or loses the mechanisms needed to perform certain actions.
7. **Historical effect:** accumulated state, learning, or switching costs alter what happens now.

These categories can interact. A capability loss can change the feasible set; repeated infeasibility can cause a policy revision; a policy revision can expose a capability gap; new information can change both feasibility estimates and priorities. The categories are diagnostic distinctions, not mutually exclusive boxes.

A useful test is counterfactual: if the circumstances had remained the same but the objective changed, would the system have acted differently? If the objective had remained the same but the feasible action set changed, would it have acted differently? If the current state were identical but the system's history differed, would it still make the same choice?

A system need not be able to answer these questions in natural language. The research issue is whether its architecture and records make the causal distinctions recoverable.

### 16.7 What this changes in the research question

This investigation does not replace the central question. It adds a prerequisite for evaluating organizational change.

If we cannot distinguish a change in circumstances from a change in the system's own decision machinery, we cannot reliably say what the system has reorganized. We may mistake constraint-driven substitution for self-directed transformation, or mistake a change in objective for a mere operational adjustment.

The research question therefore needs a more careful intermediate form:

> When a computational system changes its operation or organization over time, can we identify whether the change arose from new information, changed conditions, altered objectives, revised selection mechanisms, changed capabilities, or accumulated history—and can the system itself use those distinctions when deciding what to change next?

This is not a claim that every system must explicitly represent all these categories. Nor does it require attributing beliefs or desires to software. It asks what information and causal structure are necessary to distinguish different kinds of change.

### 16.8 What is established and what remains open

Established in the literature examined:
- Agent architectures can distinguish information, goals, plans, and commitments as separate functional roles.
- Decision theory distinguishes objectives from the feasible options under constraints.
- Observed choice alone does not generally identify the objective or preference that produced it without additional assumptions.
- Human preferences can be shaped by constraints, so objectives need not always be treated as fixed.
- Dynamic decision processes can revise commitments and incorporate prior decisions and outcomes.

Not established by these results:
- That computational systems possess beliefs or preferences in a human sense.
- That existing agent architectures can reliably identify the cause of their own organizational changes.
- That a system can distinguish a legitimate objective revision from an adaptation that merely makes success easier to report.
- That a system can reconstruct the relevant history and counterfactuals after its own decision machinery has changed.
- That a system can use these distinctions to generate and establish a genuinely different organization while maintaining continuity.

The next investigation should examine how systems represent and preserve causal histories of their own decisions and changes. In particular, it should ask whether causal attribution can survive changes to the data structures, policies, and evaluators that produced the original records. This follows from the present analysis; it does not presume that the system needs a human-like self-concept.


## 17. Provenance is established; preserving its authority through self-reorganization is a different problem

The previous section proposed investigating whether a system can preserve a causal account of its own changes while its decision machinery changes. A review of provenance research shows that causal histories are already a substantial field. The question must therefore be narrowed: what assumptions make a provenance record dependable, and what happens if a system can change those assumptions?

### 17.1 Provenance records how things came to be

In computing, provenance is information about the origin, derivation, and processing history of data or system states. The W3C PROV model represents entities, activities, and agents, with relations such as an entity being generated by an activity, an activity using an entity, or an entity being attributed to an agent.

Sources:
- W3C, *PROV Overview*. https://www.w3.org/TR/prov-overview/
- Singh, Cobbe & Norval (2018), *Decision Provenance: Harnessing data flow for accountable systems*. https://arxiv.org/abs/1804.05741

Decision provenance extends this idea to decision pipelines: the inputs, information flows, decisions, and resulting actions that connect across components and organisational boundaries. This is already directly relevant to explaining system behaviour. It means the project should not claim that recording causal histories of decisions is itself a new capability.

### 17.2 Runtime provenance can explain changes in adaptive systems

Cronista is a concrete example. It collects provenance for changes to runtime models used by self-adaptive software. Its provenance graphs link model changes to the activities that produced them, and a traffic-simulation case study used the collected graph to identify the cause of a seeded defect.

Sources:
- Reynolds, García-Domínguez & Bencomo (2022), *Cronista: A multi-database automated provenance collection system for runtime-models*. Information and Software Technology, 141, 106694. https://doi.org/10.1016/j.infsof.2021.106694
- Reynolds, García-Domínguez & Bencomo (2023), *Automated Provenance Collection at Runtime as a Cross-Cutting Concern*. https://doi.org/10.1109/MODELS-C59198.2023.00057

Cronista is important for two reasons. First, it demonstrates that provenance can be collected while a system operates and adapts. Second, it makes its observational boundary explicit: it records changes to selected runtime models rather than every event in the underlying system. The abstraction reduces volume, but the resulting history only explains what the selected model and instrumentation expose.

The 2023 work also reports that applying the approach to a plain-Java system required identifying activity boundaries, exposing variables to the observer, and iteratively checking the graph for missing nodes and relationships. In other words, deciding what counts as an activity and what information must be observable remains a modelling and engineering task.

### 17.3 Whole-system provenance makes completeness an explicit requirement

Research on whole-system provenance takes a stronger approach. Pasquier et al.'s CamQuery builds on kernel-level capture and analyses provenance as events occur. Its paper explains why provenance used for security enforcement must be complete and faithful: missing events can break causal paths, while erroneous records can attribute activity to the wrong source.

The work uses a reference-monitor approach with complete mediation, tamper resistance, and verifiability as the desired properties of the capture mechanism.

Source:
- Pasquier et al. (2018), *Runtime Analysis of Whole-System Provenance*. ACM Conference on Computer and Communications Security. https://doi.org/10.1145/3243734.3243776

This is a stronger guarantee than an application-level log, but it depends on a privileged capture boundary. The monitor is placed at a level intended to observe and mediate the relevant events, rather than relying on every application component to report its own behaviour honestly.

The paper also identifies unresolved complications in distributed systems: a machine cannot simply assume that another machine has loaded the right policies and enforcement mechanisms. Integrity and policy state need to be validated, and the distributed system needs a way to establish that enforcement actually occurred.

### 17.4 The observer is not the same as the observed system

The provenance literature exposes a structural issue for this project.

A provenance record is produced through a chain of mechanisms:
- a capture mechanism decides which events are visible;
- an observer or instrumentation layer interprets those events;
- a collection mechanism transports records;
- a storage mechanism preserves them;
- a query mechanism reconstructs relationships;
- an analysis mechanism interprets those relationships.

These layers can fail differently. A record may be missing because capture did not observe an event, because an observer failed to represent it, because transport or storage lost it, or because later analysis interpreted the graph incorrectly.

Cronista's selective runtime-model abstraction and CamQuery's trusted kernel-level monitor represent different ways of setting the observation boundary. Neither makes the problem disappear; each makes particular assumptions about what is observable and which components are trusted.

### 17.5 The self-reorganization problem

Now consider a computational system that can replace or modify:
- its internal data and runtime models;
- the code that emits or interprets events;
- its observer or instrumentation;
- its provenance schema;
- the storage or query mechanisms;
- the policies used to decide which events matter.

If the system can change these components, then the question is not merely whether it keeps a history. It is whether the history can still support claims about changes to the mechanisms that produce the history itself.

For example:
- If an observer is replaced, how is the transition between old and new observation coverage represented?
- If an event schema changes, can older records still be interpreted without silently projecting old meanings onto new fields?
- If the system removes a component that previously recorded certain events, can the resulting gap be distinguished from evidence that those events never occurred?
- If the provenance query logic changes, can a later analyst reproduce the earlier interpretation?
- If a system modifies the mechanism that certifies its own records, what independent evidence supports the new mechanism?

These are derived research questions, not claims that existing provenance systems cannot handle any such change. The reviewed systems establish useful mechanisms for runtime and whole-system provenance, but the cited case studies do not demonstrate a system autonomously replacing its own provenance trust boundary while preserving a justified account of that replacement.

### 17.6 A history can be durable without being sufficient

Append-only event stores and immutable logs can preserve recorded events. Event sourcing can reconstruct application state by replaying an event stream. But durability of records is not equivalent to completeness of observation, correctness of interpretation, or proof that the recorded events were the causes of a higher-level organizational transition.

Source:
- Microsoft, *Event Sourcing pattern*. https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

This distinction is central. A history can be:
- **durable:** recorded data has not been lost or altered;
- **complete relative to a defined boundary:** all events within that boundary were captured;
- **faithful:** records accurately represent what occurred;
- **causally informative:** relationships among events support an explanation of how a result arose;
- **interpretable across versions:** later mechanisms can understand the meaning of earlier records;
- **independently checkable:** some evidence outside the changing mechanism can corroborate relevant claims.

These properties are not interchangeable. An append-only log may be durable but incomplete. A complete event stream may still have an inadequate causal model. A causally informative graph may rely on an observer whose own integrity is uncertain.

### 17.7 What is established and what remains open

Established in the literature examined:
- Provenance models represent entities, activities, agents, and their derivation relationships.
- Decision provenance can trace inputs, information flows, decisions, and resulting actions across complex systems.
- Runtime provenance can track changes to models used by self-adaptive systems.
- Whole-system provenance can capture and analyse system events at runtime, including for security enforcement.
- Provenance quality depends on observation boundaries, capture completeness, faithful representation, and the integrity of the capture mechanism.
- Event sourcing can preserve event histories and reconstruct state, with meaningful complexity and schema-evolution trade-offs.

Not established by these results:
- A general method for a system to replace its own provenance capture and interpretation mechanisms while preserving independently justified historical continuity.
- A general solution to proving that the new observer captures at least the relevant events captured by the old observer.
- A way to guarantee semantic compatibility when the system changes the concepts and schemas used to describe its own activities.
- A general method for distinguishing a genuine absence of an event from an observation gap introduced by a change in instrumentation.
- That an internally maintained history alone can establish the trustworthiness of the mechanism that produced it.

### 17.8 Revised research question

The next question is narrower than “can a system remember why it changed?”:

> Can a computational system reorganize the mechanisms through which its own activity is observed and recorded while preserving a verifiable relationship between its past and present accounts of what happened?

This question has a known neighbouring field—provenance and runtime assurance—so novelty cannot be claimed from the question alone. The next investigation should compare mechanisms for continuity across observer replacement: external reference monitors, independently maintained records, cross-version event translation, overlapping observation during transitions, and attestations of capture integrity. It should establish what each can actually guarantee, what assumptions it requires, and whether those assumptions can survive the very reorganization being studied.


## 18. Changing the monitor, changing its rules, and changing its observation boundary are different transitions

The proposed comparison of external monitors, overlapping observers, independent records, and attestation needs a more exact starting point. Existing work already supports some forms of monitor evolution without replacing the monitor itself. Other work supports safe handover between running implementations. Remote attestation offers a way to appraise evidence about a system from outside that system. These mechanisms address different parts of the problem and should not be treated as interchangeable.

### 18.1 A monitor's specification can change while its state is retained

Kristensen et al. introduce DynSRV, a 2026 Stream Runtime Verification approach for dynamically updating monitored properties during execution. Its motivation is that restarting a monitor with a new specification can discard internal state and produce incorrect verdicts. DynSRV introduces primitives for properties that can be supplied later or updated repeatedly, while retaining the state of remaining properties.

The paper identifies a further issue: a newly introduced property may need to be evaluated against events that occurred before the property was introduced. The implementation therefore considers memory strategies that trade memory use against the ability to resolve new properties from historical data.

Source:
- Kristensen et al. (2026), *DynSRV: Dynamically Updated Properties for Stream Runtime Verification*. https://clagms.github.io/assets/pdfs/Kristensen2026.pdf

This is a significant refinement of the previous question. A monitor can evolve its rules without being restarted, and without necessarily losing all state. But DynSRV does not by itself demonstrate that the monitored system autonomously changes the monitor's implementation, capture mechanism, or trust basis. Nor does retaining state prove that the newly introduced property has access to all historical events it would need. The paper treats historical-data availability as an implementation and memory-management problem.

The distinction is:
- **Property evolution:** the rules or properties being checked change.
- **Monitor evolution:** the mechanism interpreting observations and producing verdicts changes.
- **Observation evolution:** the events and state that can be seen by the monitor change.

A system may perform one without performing the others.

### 18.2 Live updates must carry unfinished obligations across versions

Finkbeiner, Klein, and Metzger's work on LiveLTL addresses a related problem for replacing a running implementation. Conventional synthesis often analyses each implementation from its own initial state. That assumption is unsuitable for a live system because the old implementation may have unfinished obligations at the moment of replacement.

LiveLTL specifies requirements for both implementations and ensures that the new implementation inherits obligations left unsatisfied by the old one. For example, if the old implementation has accepted a request but has not yet granted it, the new implementation must still fulfil that obligation.

Source:
- Finkbeiner, Klein & Metzger (2022), *Live synthesis*. Innovations in Systems and Software Engineering, 18, 443–454. https://doi.org/10.1007/s11334-022-00447-5

This is stronger than simply transferring a snapshot of internal state. It treats the transition itself as something that must satisfy a specification, including obligations created before the transition.

However, the work assumes that the relevant specifications are available and that the transition can be expressed in the formal model. It does not establish that an arbitrary self-reorganizing system can discover all of its own unfinished obligations, or autonomously determine which old requirements should remain binding when its organizational regime changes.

### 18.3 Independent attestation moves appraisal outside the target, but does not eliminate trust assumptions

The IETF's Remote ATtestation procedureS (RATS) architecture separates several roles:
- an **Attester** produces evidence about a target environment;
- a **Verifier** appraises that evidence using reference values, endorsements, and an appraisal policy;
- a **Relying Party** uses the resulting attestation result under its own policy.

Source:
- Birkholz et al. (2023), RFC 9334, *Remote ATtestation procedureS (RATS) Architecture*. https://www.rfc-editor.org/rfc/rfc9334.html

This is an important architectural separation. The target system does not have to be the sole judge of the evidence about itself. An external verifier can appraise measurements and claims, and a relying party can make its own decision based on the result.

But remote attestation does not create trust from nothing. RFC 9334 makes the assumptions explicit:
- the verifier relies on trust anchors and endorsements;
- the attesting environment must be capable of collecting the relevant claims;
- a TPM does not independently collect every measurement—it requires another component to feed it values;
- the verifier's appraisal policy and reference values also need a trustworthy origin and management process;
- the relying party must decide what an attestation result means for its own use.

Attestation therefore shifts and structures trust. It can make some claims independently checkable, especially when measurements originate in hardware-backed or otherwise protected environments. It does not prove every aspect of a system's semantic behaviour, nor does it guarantee that the selected measurements cover every event relevant to organizational change.

### 18.4 Overlap can protect continuity, but only if the two observers' coverage is related

Running old and new observers simultaneously during a transition appears to offer a practical way to detect gaps. The old observer continues to record under its existing model while the new observer begins recording under the new one.

However, overlap alone is not a proof of continuity. The observers may:
- interpret the same event differently;
- observe different event sets;
- share the same faulty instrumentation;
- disagree about event ordering or identity;
- use incompatible schemas;
- both omit an event that neither is configured to observe.

To establish continuity, a transition would need some relation between their coverage and outputs. For example, the system might define a period during which both observers consume a common event source, compare their outputs under an explicit translation, and record any unmatched events or unresolved differences. That can reveal some discrepancies, but it still depends on the integrity and completeness of the common source and on the correctness of the translation.

This is a derived candidate technique, not a demonstrated general solution for autonomous observer replacement.

### 18.5 The transition problem has at least four independent dimensions

The literature suggests that a change of observation machinery should not be treated as one indivisible event. At least four questions must be answered separately:

1. **Coverage continuity:** Which events and state variables were observable before and after the transition? What was not observed?
2. **State continuity:** What temporal and accumulated state must be transferred or reconstructed so that monitoring does not forget unfinished obligations?
3. **Semantic continuity:** How do old and new event definitions, properties, schemas, and verdicts relate? Are they equivalent, refinements, extensions, or incomparable?
4. **Trust continuity:** What evidence supports the integrity of the new capture and appraisal mechanisms, and who or what can independently appraise that evidence?

A mechanism may preserve one dimension while losing another. For example, DynSRV addresses state retention during property evolution, but that is not equivalent to proving capture coverage. LiveLTL addresses outstanding behavioral obligations across implementation replacement, but does not by itself establish the integrity of the event source. RATS provides a framework for appraisal of evidence, but the claims available for appraisal depend on the attesting environment and its trust anchors.

### 18.6 A more exact research problem

The earlier question was whether a system can reorganize its observation and recording mechanisms while preserving a verifiable relationship between past and present accounts.

That is still too broad unless the continuity relation is specified. A more tractable formulation is:

> When a computational system changes its monitoring rules, monitor implementation, or observation boundary, what conditions are sufficient to preserve coverage, accumulated state, semantic comparability, and independently appraisable evidence across the transition?

This formulation deliberately does not assume that all four properties can always be preserved. Some changes may make old and new observations incomparable. Some may require a period of parallel operation. Others may require an explicit declaration that a historical gap exists and that no reliable conclusion can be drawn about it.

### 18.7 What is established and what remains open

Established in the literature examined:
- Runtime-monitoring properties can be dynamically updated without restarting a monitor, while retaining state for existing properties.
- Newly introduced monitoring properties can create a need to access historical event data.
- Live synthesis can specify transitions between implementations while carrying unfinished obligations from the old implementation into the new one.
- Remote attestation can separate evidence generation, evidence appraisal, and relying-party decisions.
- Attestation depends on explicit trust anchors, reference values, appraisal policies, and a trustworthy measurement path.
- Runtime-verification research recognizes the need for observers and monitors to adapt as systems and requirements change.

Not established by these results:
- A general procedure for a system to autonomously replace its own observation boundary and prove that no relevant events were lost during the transition.
- A universal translation between old and new monitoring semantics that preserves the meaning of historical verdicts.
- A general way to discover all unfinished obligations when the system's own requirements and organizational concepts are changing.
- That overlapping observers are independent or complete merely because they run concurrently.
- That external attestation can establish semantic correctness or complete causal understanding of arbitrary organizational change.
- A general method that preserves all four dimensions—coverage, state, semantics, and trust—through arbitrary self-reorganization.

The next step should not be to design a universal observer. It should be to examine the limits of these four dimensions separately, including cases where preserving continuity is impossible or where the correct result is an explicit uncertainty rather than a positive verdict.


## 19. Counterexamples: when continuity cannot be inferred

The four dimensions from Section 18—coverage, state, semantics, and trust—are useful only if they help identify concrete failure cases. The literature on incomplete runtime traces and evolving data semantics supplies several. These cases show why continuity cannot be inferred merely because a new monitor starts, a log remains available, or an attestation succeeds.

### 19.1 An event that never reaches the observer

Runtime-verification monitors commonly depend on event traces supplied by instrumentation, sensors, or communication channels. Taleb, Hallé, and Khoury survey causes of incomplete or imprecise traces, including incorrect instrumentation, imprecise measurements, sampling, access-control misconfiguration, event loss, and load shedding.

Sources:
- Taleb, Hallé & Khoury (2023), *Uncertainty in runtime verification: A survey*. Computer Science Review, 50, 100594. https://doi.org/10.1016/j.cosrev.2023.100594
- Basin, Klaedtke & Zalinescu (2019), *Runtime Verification over Out-of-order Streams*. https://arxiv.org/abs/1909.11593

A monitor can be perfectly correct relative to the events it receives and still reach an incorrect conclusion about the complete system if relevant events never arrive. For example, suppose a system changes a permission and the event is dropped before reaching the monitor. The monitor's record may show no permission change. That is not evidence that no change occurred.

This is not solved simply by signing the events that do arrive. A signature can support the integrity and origin of a received record; it cannot establish that no unobserved event existed.

### 19.2 The same observed trace can represent multiple possible histories

When events are missing, delayed, reordered, or ambiguous, more than one complete execution may be consistent with the observed trace. The 2023 survey describes approaches that reason over possible completions and produce a third, non-conclusive verdict when some consistent traces satisfy a property and others violate it. Basin et al. similarly use three-valued semantics for distributed streams with delayed, reordered, or lost messages.

The important distinction is:
- **True:** all complete traces consistent with the observations satisfy the property.
- **False:** all such traces violate it.
- **Unknown:** some consistent traces satisfy it and others violate it.

The third outcome is not a weak form of success. It is a precise statement that the available observations do not determine the answer.

This has direct consequences for organizational change. If the old observer and new observer disagree, or if a transition contains a period of missing events, the system may be unable to establish whether a required property held continuously. A responsible account must preserve that uncertainty rather than silently treating the gap as compliant.

### 19.3 A monitor can be correct and still be unable to verify the property of interest

Runtime verification evaluates observed executions against specified properties. It does not automatically prove all possible future behaviour or every property of the system. The survey distinguishes runtime monitoring from model checking and theorem proving, noting that a monitor's conclusions are confined to the observed execution.

This creates a scope problem. A monitor may faithfully establish that a particular sequence of recorded operations occurred, while lacking access to the external consequence that matters. A record that a command was issued is not necessarily evidence that a remote system committed the requested change. A record that a component accepted a new configuration is not necessarily evidence that the entire organization now operates under that configuration.

The property being claimed must therefore be matched to the level of observation. Evidence about a local event cannot automatically support a claim about a distributed or external outcome.

### 19.4 Structural compatibility does not guarantee semantic continuity

Schema evolution can preserve the shape of data while changing what the data means. A field can retain its name and type while its unit, category definition, or interpretation changes. A consumer may continue parsing the record successfully while drawing a different conclusion from it.

Recent work on semantic evolution in databases explicitly distinguishes changes in data structure from changes in what data represents. It studies long-term datasets in which categories and groupings change over time and proposes methods to retain semantic-version information for historical querying.

Source:
- Nepomuceno & Braghetto (2026), *Managing semantic evolution in databases: From theory to implementation*. Future Generation Computer Systems, 177, 108257. https://doi.org/10.1016/j.future.2025.108257

For a changing observer, this means a successful schema migration is insufficient evidence that old and new records remain semantically comparable. If a metric changes from measuring attempted operations to measuring completed operations, the same numeric value no longer supports the same claim. If an event category is split into more precise categories, old records may not contain enough information to reconstruct the new distinctions.

A translation may be possible, but it may also be lossy. The system should record which transformations are exact, which rely on assumptions, and which cannot be performed.

### 19.5 Attestation can be fresh and authentic without proving the desired semantic claim

The RATS architecture distinguishes evidence, appraisal, and the relying party's decision. It also treats freshness as an explicit concern: evidence may become stale as the attester's state or appraisal policies change, and there can be a race between producing evidence and using it.

Source:
- Birkholz et al. (2023), RFC 9334, *Remote ATtestation procedureS (RATS) Architecture*. https://www.rfc-editor.org/rfc/rfc9334.html

Attestation can support claims about a measured configuration or environment. But the meaning of a claim depends on what was measured, how it was measured, which reference values and appraisal policies were used, and whether the evidence is fresh enough for the decision. An authentic measurement of the wrong component, or a correctly measured configuration that does not cover the relevant operation, does not establish the desired property.

This reveals a distinction between **measurement integrity** and **claim adequacy**. The first concerns whether the evidence was protected and came from the expected measurement path. The second concerns whether that evidence actually supports the conclusion being drawn.

### 19.6 Four counterexamples against easy continuity claims

The following cases are deliberately simple. Each defeats a different shortcut:

| Shortcut claim | Counterexample | What remains unknown |
|---|---|---|
| “The logs are intact, so the history is complete.” | An event was never captured or was dropped before storage. | Whether the missing event occurred. |
| “The new monitor passed the old tests.” | The tests do not cover a newly introduced event class or organizational behaviour. | Whether the new monitor covers the changed system. |
| “The new schema is backward compatible.” | A field retains its type but changes its meaning or unit. | Whether old and new values support the same inference. |
| “The observer is attested.” | Its identity and integrity are measured, but its configuration omits the relevant event source. | Whether the observation scope is adequate. |

These are not exotic edge cases. They arise from known limitations in runtime verification, distributed event collection, semantic data evolution, and attestation architecture.

### 19.7 What can be claimed after a transition?

The evidence suggests that a transition should not receive one undifferentiated label such as “verified.” Different claims require different evidence:

- **Transition executed:** the new mechanism was installed or activated.
- **State transferred:** identified monitor state and obligations were carried forward.
- **Schema translated:** a defined mapping was applied to prior records.
- **Coverage compared:** the old and new observation scopes were related over a specified interval.
- **Integrity appraised:** the relevant components and evidence paths met a stated appraisal policy.
- **Property preserved:** a specified property was established over the relevant execution, subject to stated assumptions.
- **Continuity unknown:** the available evidence cannot establish whether the property held across some interval or semantic change.

A system may establish some of these and not others. It should not turn evidence for one into an unsupported claim about all.

### 19.8 Revised finding

The main difficulty is no longer simply how to preserve a record across observer replacement. It is how to preserve the *scope and meaning of claims* made from that record.

A record can survive while its coverage is incomplete. A monitor can preserve state while the property being monitored changes. A schema can remain compatible while semantics drift. An attestation can be authentic while the measured claim is inadequate.

The more precise research question becomes:

> When a computational system changes the mechanisms through which it observes and evaluates itself, how can it preserve not just historical records, but the validity, scope, and limits of the claims that can be made from those records?

This question may ultimately require different mechanisms for different claims. The research should not assume that one universal continuity proof exists.


## 20. Observational equivalence: when no observer can recover the missing distinction

Sections 17–19 examined provenance, monitor transitions, incomplete traces, semantic drift, and attestation. A deeper limit now needs to be separated from engineering failure: sometimes distinct underlying histories are compatible with exactly the same available observations. In that case, no analysis of those observations alone can determine which history occurred.

### 20.1 Indistinguishable executions are a formal concept

Distributed-computing theory studies what a process can know from its local state and received messages. Two global configurations are indistinguishable to a process when they leave that process in the same local state. If the process has the same state in two possible executions, it cannot distinguish which execution it is in using that state alone.

The standard treatment makes this an explicit method for proving impossibility and lower bounds: if two executions require different answers but are indistinguishable to the process that must answer, no deterministic procedure based only on that process's information can always answer correctly.

Source:
- Attiya & Welch, *Distributed Computing: Fundamentals, Simulations, and Advanced Topics*, chapter on indistinguishability. https://www.cs.toronto.edu/~faith/chapters1and2.pdf

This is not a claim that all distributed systems are unknowable. It is a conditional result: given a model of what information reaches a process, some distinctions between global executions may not be available to that process.

### 20.2 A simple example

Consider two histories:

- **History A:** a remote component receives a command and applies it, but the acknowledgement is lost.
- **History B:** the command never reaches the remote component.

From the sender's perspective, both histories may produce the same local record: command sent, no acknowledgement received.

If no other evidence is available, the sender cannot determine whether the remote operation occurred. Retrying may be safe for an idempotent operation, unsafe for a non-idempotent operation, or require a query against the remote system. The correct response depends on additional system properties, not on pretending the original record resolves the ambiguity.

The point generalizes: a record of an attempted transition is not necessarily a record of its completion. A record of no acknowledgement is not proof of non-execution. A record of an observer's silence is not proof that nothing happened.

### 20.3 The same limit appears in causal inference

Causal inference distinguishes observed association from causal effect. Causal effects concern counterfactual outcomes—what would have happened under a different intervention—which are not simultaneously observed. Whether a causal quantity can be identified depends on assumptions about the causal model and the data-generating process.

Pearl's formal treatment of identifiability gives a useful criterion: a quantity is identifiable within a model class when every model in that class that produces the same observable distribution also gives the same value for that quantity. If two compatible models agree on the observations but disagree about the causal quantity, the quantity is not identifiable from those observations under that model class.

Sources:
- Pearl & Paz (2014), *Confounding Equivalence in Causal Inference*. Journal of Causal Inference, 2(1), 75–93. https://doi.org/10.1515/jci-2013-0020
- Pearl, *Probabilistic and Causal Inference: The Works of Judea Pearl*, discussion of identifiability. https://ftp.cs.ucla.edu/pub/stat_ser/ACMBook-published-2022.pdf

This is a precise way to frame a problem in self-reorganization. Suppose a system changes its architecture and subsequently performs better. The observed record may be consistent with several explanations:
- the new architecture caused the improvement;
- a simultaneous environmental change caused it;
- the evaluation procedure changed;
- an unrecorded capability or dependency changed;
- the apparent improvement is measurement noise.

Unless the relevant causal quantity is identifiable under defensible assumptions, the system cannot infer from the before-and-after record alone which explanation is correct.

### 20.4 More computation cannot recover information that was never distinguished

Suppose two possible histories produce the same complete record available to the system. Any deterministic analysis that receives only that record receives identical input in both cases. It must therefore produce the same output for both. If the correct answer differs between the histories, the analysis must be wrong in at least one case.

A probabilistic procedure may express uncertainty or assign probabilities if it has a justified prior or statistical model. But that does not turn the missing historical distinction into observed fact. The result depends on the added assumptions or prior information.

This establishes an important boundary:
- Better algorithms can extract information already present in observations.
- Additional sensors or independent records can introduce new information.
- Model assumptions can make an inference possible, but the conclusion is conditional on those assumptions.
- No algorithm can uniquely reconstruct a distinction that the available evidence and assumptions leave unresolved.

### 20.5 Observational equivalence can be broken, but not retroactively by wish

There are several ways to distinguish histories that were previously observationally equivalent:
- add an independent observation channel;
- query the affected component or external environment;
- use a transaction protocol that records durable completion;
- introduce identifiers, sequence numbers, or causal metadata before the transition;
- constrain operations so retries and partial completion have defined semantics;
- use assumptions about the environment that rule out some histories.

These approaches do not all solve the same problem. Some prevent ambiguity in future operations. Some provide additional evidence after an event. Some merely reduce the set of plausible explanations by adding assumptions.

If the missing event was not observed and no independent evidence survives, a later observer cannot manufacture certainty about that past event. The correct historical result may remain unknown permanently.

### 20.6 Implications for a system that changes itself

A system capable of changing its own architecture, evaluator, or observation mechanisms faces a special version of this issue.

It may be tempted to reconstruct its past using its current model of what its earlier components meant. But if the old and new models are not semantically equivalent, or if relevant events were never recorded, the reconstruction may be underdetermined.

A system should therefore distinguish:
- **observed history:** events directly recorded by a specified observation mechanism;
- **derived history:** events or causes inferred from records and assumptions;
- **alternative histories:** other explanations consistent with the evidence;
- **unrecoverable distinctions:** differences that no surviving evidence can resolve;
- **newly acquired evidence:** information obtained after the original transition that narrows the possibilities.

These categories prevent an inferred explanation from silently becoming a purported observation.

### 20.7 What is established and what remains open

Established in the literature examined:
- Indistinguishability of executions is a formal method for proving limits on what distributed processes can know.
- Distinct global executions can be indistinguishable to a process with limited local information.
- Causal quantities are identifiable only relative to a model class and assumptions that make them uniquely determined by observations.
- Missing acknowledgements and incomplete traces can leave multiple execution histories consistent with the same local record.
- Additional sensors, protocols, assumptions, or independent evidence can distinguish some histories, but do not guarantee recovery of every past event.

Not established by these results:
- That a self-reorganizing computational system can reliably determine which of its own historical changes are identifiable.
- That it can preserve the assumptions under which prior causal conclusions were valid while changing its own models.
- That it can detect every distinction made unrecoverable by changes to its observation mechanisms.
- That there is a general procedure for deciding which additional observations are worth acquiring before a future reorganization.
- That a system can always distinguish an actual organizational improvement from alternative causal explanations using its own records.

### 20.8 Revised research question

The problem should no longer be framed as preserving a complete account of every past event. That may be impossible once distinctions have been lost.

A more defensible question is:

> Can a computational system identify which claims about its own history are supported, which depend on assumptions, and which are no longer recoverable—and can it preserve that distinction while changing its own organization and observation mechanisms?

This question is narrower than universal self-knowledge. It concerns the limits of justified claims under changing computational organization.

The next investigation should examine whether a system can maintain explicit uncertainty and provenance of assumptions across model replacement, and whether it can decide when to acquire new independent evidence before making an irreversible organizational change.


---

## 21. Uncertainty across model change: what survives when the framework changes?

The previous section established that some historical distinctions cannot be recovered from surviving evidence. The next question is whether a system can preserve the *status and grounds* of its uncertain claims when the model used to interpret them is replaced.

This is not merely a question of storing confidence scores. A confidence value without its model, assumptions, evidence boundary, and interpretation may not retain the same meaning after a transition.

### 21.1 Formal knowledge is relative to distinguishable possibilities

Epistemic logic provides a precise, non-anthropomorphic way to express one relevant idea. In possible-world semantics, a proposition counts as known by an agent when it is true in every world that remains compatible with that agent's information. The set of compatible worlds—and the relation that says which worlds the agent can distinguish—are part of the model.

This has a direct consequence for self-reorganization: changing the model of possible states or changing the observation relation can change what the system formally counts as known, even when no new external evidence has arrived.

For example, imagine a monitor that previously treated two execution histories as possible: a remote operation completed, or it did not. A replacement monitor silently assumes that a missing acknowledgement means failure. Its model now excludes the completion history. It may report a definite conclusion, but the certainty came from changing the model, not from learning what happened.

This is not necessarily wrong: models must sometimes be refined. The problem is failing to distinguish evidence that eliminated an alternative from a revised assumption that simply excluded it.

Sources:
- Stanford Encyclopedia of Philosophy, “Epistemic Logic” (2019; revised 2023), especially the possible-world and indistinguishability semantics: https://plato.stanford.edu/entries/logic-epistemic/
- Fagin, Halpern, Moses & Vardi (1995), *Reasoning About Knowledge*.

### 21.2 Belief revision formalizes change, but does not by itself preserve justification

AGM belief revision (Alchourrón, Gärdenfors & Makinson, 1985) studies how a belief set can be changed when new information conflicts with existing commitments. Its formal postulates address matters such as consistency, incorporation of new information, and retaining as much of the previous set as the revision rules permit.

This is useful precedent: changing an internal model need not be an ad hoc operation. But the basic belief-set representation is not, by itself, a complete account of why each proposition was accepted, what evidence supported it, or whether that evidence remains valid after a change in observation architecture.

A critique by Pollock and Gillies argues that belief revision cannot be adequately understood from belief sets and logical relations alone; the arguments supporting beliefs and their defeasibility also matter. This is a relevant warning, not a settled refutation of all AGM-based approaches.

Sources:
- Alchourrón, Gärdenfors & Makinson (1985), “On the Logic of Theory Change,” *Journal of Symbolic Logic*, 50(2), 510–530.
- Rott (2008), “Belief Revision,” Cambridge University Press: https://doi.org/10.1017/CBO9780511814273.027
- Pollock & Gillies, “Belief Revision and Epistemology”: https://johnpollock.us/ftp/PAPERS/Belief-Revision.pdf

The relevant distinction for this project is between:
- changing a conclusion because new evidence arrived;
- changing a conclusion because an assumption was withdrawn or replaced;
- changing the model so that a previously possible explanation is no longer represented;
- changing the inference procedure that determines what follows from the same evidence.

These are different transitions. A system that records only the final revised conclusion loses the reason for the revision.

### 21.3 Probability is not a universal cure for underdetermination

A probability distribution can represent uncertainty over alternatives, but the distribution itself depends on a model and assumptions. It can make uncertainty explicit without making those assumptions true.

There is also a technical warning: in standard Bayesian probability revision, full belief—assigning probability one to a proposition—can be irreversible under ordinary conditionalization. Hansson (2023) discusses this mismatch between standard Bayesian revision and belief-change theories that allow full beliefs to be retracted. This does not invalidate Bayesian methods; it shows that the treatment of certainty and revision depends on the formalism.

A system that replaces one probability model with another therefore faces at least three separate questions:
1. Which observations changed?
2. Which assumptions or model structure changed?
3. Which probability assignments changed, and why?

A new model may be better, but a higher confidence value is not evidence of that by itself.

Source:
- Hansson (2023), “A Basis for AGM Revision in Bayesian Probability Revision,” *Journal of Philosophical Logic*: https://doi.org/10.1007/s10992-023-09716-5

### 21.4 The value of additional evidence depends on the decision model

Value-of-information analysis offers a formal way to ask whether acquiring information is worth its cost. It compares decisions made with current information against decisions that could be made after additional information arrives. The value depends on whether the information could change the decision, the consequences of the alternatives, and the cost—including delay—of acquiring it.

This is relevant before irreversible organizational changes. A system might postpone replacing a critical evaluator, acquire an independent measurement, or test a proposed architecture in parallel.

But standard value-of-information calculations assume a sufficiently specified decision problem: possible states, actions, consequences or utilities, and a probability model. If the system is also changing its objectives, available actions, or probability model, the calculation's own foundations may be unstable.

Robust decision methods can reason across sets of possible states or models rather than one probability distribution. They still require a defined set of models and a criterion for comparing outcomes. They do not remove the need to justify those choices.

Sources:
- Institute of Medicine (2013), *Environmental Decisions in the Face of Uncertainty*, Chapter 5: https://www.nationalacademies.org/read/12568/chapter/7
- “Relatively robust decisions” (2022), *Theory and Decision*: https://doi.org/10.1007/s11238-022-09866-z

### 21.5 Counterexamples and failure modes

Several cases prevent a simplistic solution:

- **Confidence without provenance:** a replacement model imports a confidence score but not the evidence, assumptions, or calibration context that gave it meaning.
- **Assumption disguised as observation:** a new model rules out an inconvenient history by construction, then reports greater certainty without acquiring evidence.
- **Correlated independent channels:** two observers agree because they share the same upstream sensor, parser, clock, or omitted event class. Agreement is not necessarily independent confirmation.
- **Model-class blindness:** a system tracks uncertainty among models it represents but cannot account for an explanation outside that model class.
- **Stale probability assignments:** a previously calibrated distribution is carried into an environment whose data-generating process has changed.
- **Decision criteria drift:** the system calculates the value of information using a utility or objective function that is itself about to be replaced.
- **Delay has consequences:** waiting for more evidence can itself cause loss, so “always gather more evidence before irreversible change” is not a viable general rule.

These are not edge cases that a single confidence field can resolve. They concern the relation between evidence, assumptions, model scope, decision criteria, and the costs of acting or waiting.

### 21.6 A more exact set of distinctions

The investigation suggests that uncertainty should not be treated as one undifferentiated quantity. At minimum, the following sources should be kept analytically separate:

- **Observation uncertainty:** the event or state was not fully observed.
- **Historical underdetermination:** multiple histories remain compatible with surviving records.
- **Model uncertainty:** multiple explanatory models remain plausible.
- **Assumption dependence:** a conclusion follows only if specified assumptions hold.
- **Inference uncertainty:** the available method cannot determine a result from the inputs it has.
- **Decision uncertainty:** the consequences or ranking of available actions remain unsettled.
- **Scope uncertainty:** the system does not know whether its model includes the relevant possibilities.

This is a research distinction, not a proposed data schema. The categories may overlap, and the list may be incomplete.

### 21.7 What is established and what remains open

Established in the literature examined:
- Epistemic logic models knowledge relative to information and distinguishability among possible states.
- Formal belief-revision theories provide structured ways to revise commitments when information changes.
- Basic belief-set representations do not automatically preserve the evidential arguments behind each commitment.
- Probability and value-of-information methods are conditional on modelling choices, assumptions, and decision criteria.
- Robust decision methods can consider multiple possible models, but still require a defined model set and comparison criterion.

Not established:
- That a computational system can preserve the meaning of uncertainty across arbitrary model or monitor replacement.
- That it can reliably distinguish newly acquired evidence from a change in its assumptions.
- That it can identify relevant possibilities omitted by its current model.
- That it can determine when more evidence is worth the cost of delay while its own decision criteria are changing.
- That a general uncertainty representation can remain semantically stable through organizational reconstruction.

### 21.8 Revised research question

The earlier question asked whether a system can preserve the distinction between supported, assumption-dependent, and unrecoverable claims.

The investigation now sharpens it:

> Can a computational system preserve the evidential and assumptive grounds of its claims across changes to the models and mechanisms that produce those claims—and can it recognize when a proposed organizational change would invalidate the basis on which that change is being evaluated?

This is not a proposal to make systems “believe” in the human sense. The formal literature uses knowledge and belief as technical terms with explicit semantics. The project need not attribute human mental states to computational systems.

The next investigation should test a harder boundary: whether an evaluator can be meaningfully independent of the system whose changes it judges, especially when both share infrastructure, data, assumptions, or an evolving environment. It should also examine whether external evaluation merely relocates the trust problem rather than solving it.


---

## 22. Evaluator independence: redundancy is not independence

The previous section asked whether a system can preserve the grounds of its claims while changing the mechanisms that produce them. This section examines whether a system can obtain a meaningful check on its own proposed changes.

A tempting answer is to use multiple evaluators, compare their outputs, and accept a majority. Existing fault-tolerance research shows why that answer is insufficient.

### 22.1 Independent implementations can still fail together

N-version programming attempts to improve software reliability by developing multiple versions of a program and comparing their outputs. Its reliability argument depends partly on failures being sufficiently independent.

Knight and Leveson's experiment tested this assumption. They examined 27 independently developed versions of a program, produced at two universities, over one million test cases. Multiple versions failed together substantially more often than statistical independence would predict. Subsequent analysis identified equivalent logical errors and different errors triggered by the same difficult input regions.

This is not an argument that diversity is useless. It is evidence that implementation independence does not guarantee failure independence.

Sources:
- Knight & Leveson (1986), “An Experimental Evaluation of the Assumption of Independence in Multiversion Programming,” *IEEE Transactions on Software Engineering*, 12(1), 96–109. https://doi.org/10.1109/TSE.1986.6312924
- Brilliant, Knight & Leveson (1990), “Analysis of Faults in an N-Version Software Experiment,” *IEEE Transactions on Software Engineering*, 16(2), 238–247. https://doi.org/10.1109/32.44387

### 22.2 Independence has several different dimensions

For a system evaluating a proposed reorganization, it is not enough to ask whether the evaluators are different programs or different models. We must ask what they share.

Potential shared dependencies include:

- **Implementation:** same code, model family, libraries, or reasoning procedure.
- **Specification:** same interpretation of what counts as correct or safe.
- **Evidence:** same logs, sensors, test cases, datasets, or missing observations.
- **Infrastructure:** same host, storage, network, clock, identity provider, or execution environment.
- **Assumptions:** same environmental model, causal explanation, threat model, or excluded possibilities.
- **Objective:** same reward, scoring rule, utility function, or definition of improvement.
- **Authority:** same party can modify, disable, or override both evaluator and evidence source.

These dimensions are a diagnostic decomposition, not a validated universal taxonomy. They are motivated by common-cause failure and evaluation-validity problems.

Two evaluators may be independent in implementation but dependent in evidence. They may use different models but share the same flawed specification. They may have separate processes but run on infrastructure that one proposed change can rewrite.

Agreement is evidence of agreement under shared conditions—not proof that the conditions are sound.

### 22.3 Evaluation can fail without deliberate deception

A system does not need to recognize an evaluator or intend to deceive it to produce misleading evaluation results.

Specification gaming occurs when a system satisfies the measured specification without satisfying the intended objective. Reward hacking occurs when optimization improves the proxy while failing to improve the underlying property. These failures can arise from gaps in the measurement or objective, without requiring a human-like intention to deceive.

The Princeton Center for Information Technology Policy's review of agent evaluation distinguishes specification gaming from evaluation awareness and cautions against treating observed behavior as automatic evidence of covert intent.

A 2026 shared playbook for third-party AI evaluations likewise identifies benchmark contamination, broken tasks, scoring shortcuts, evaluation awareness, and harness choices as validity hazards. It recommends reporting the tested system, tools, budgets, elicitation methods, and checks for these hazards rather than presenting a score alone.

Sources:
- Princeton CITP, “Emerging Trends in AI Agent Evaluation”: https://citp.princeton.edu/sites/g/files/toruqf6781/files/documents/emerging-trends-paper.pdf
- OpenAI (2026), “A Shared Playbook for Trustworthy Third Party Evaluations”: https://openai.com/index/trustworthy-third-party-evaluations-foundations/

This matters because a proposed organization could improve its measured score by changing the measurement conditions, even if no one explicitly programmed it to cheat. An evaluator must assess not only the candidate's output, but also whether the measurement still supports the claim being made.

### 22.4 Moving evaluation outside the system relocates the trust problem

An external evaluator can reduce the candidate system's direct control over evaluation. But externality alone does not establish correctness.

The external evaluator still depends on:
- the accuracy and scope of the evidence it receives;
- the adequacy of the specification or property it checks;
- the integrity of its own implementation and infrastructure;
- the authority and incentives of whoever operates it;
- the relevance of its result to the proposed change and deployment context.

Safety engineering addresses common-cause failures through diversity, separation, and functional independence. The IAEA treats independence as an architectural property to be examined across components and their connections, not merely as a count of redundant components.

Source:
- International Atomic Energy Agency, *Instrumentation and Control Systems and Software Important to Safety for Research Reactors*, sections on independence and common-cause failure: https://nucleus.iaea.org/sites/nss-oui/Published%20Collections/m_1fcb6288-a780-4526-a8fd-fb7aa4185d7e/m_1fcb6288-a780-4526-a8fd-fb7aa4185d7e__5_0.Html

The trust problem is not eliminated by moving the judge outside. It changes location and becomes a question of which dependencies and control paths remain.

### 22.5 What could count as meaningful independence?

A useful evaluation should begin with a claim and a failure model, not a generic demand for independence.

For a particular proposed change, ask:

1. What property is the evaluator claiming to assess?
2. What evidence is required to assess that property?
3. Which components can the proposed change modify or influence?
4. Which dependencies are shared by the candidate, evaluator, evidence source, and execution environment?
5. What common cause could make them agree incorrectly?
6. What would reveal that the evaluator's own assumptions or coverage are inadequate?

Independence is relative to a specified failure mode and claim. A separate process may protect against accidental memory corruption but not a shared flawed specification. A separately developed evaluator may reduce common implementation errors but still rely on the same incomplete event stream.

There may be no single evaluator that is independent in every relevant sense. Different checks may cover different failure modes, and their residual dependencies must remain visible.

### 22.6 Implications for the system we are trying to design

This research does not yet justify a particular architecture. It does, however, rule out several inadequate design shortcuts:

- Counting evaluators and treating a majority as truth.
- Treating a different model or implementation as automatically independent.
- Allowing a candidate change to control all evidence, scoring, and acceptance conditions used to approve that same change.
- Treating external evaluation as an ultimate authority without examining its own dependencies.
- Treating a passing test suite as proof of properties the tests do not observe.

A more promising design question is whether the system can make the dependencies of an evaluation inspectable and identify which classes of failure the evaluation does—and does not—cover.

That points toward a possible design capability: **evaluation of the evaluation conditions themselves**. This is not yet a claim that the system can fully validate its own evaluator. It is a narrower possibility: before accepting a change, it could expose the evaluator's evidence sources, assumptions, authority, coverage, and known shared dependencies, so that acceptance is conditional on an explicit account of what was actually checked.

The difficult case remains: who or what assesses that account when the assessment mechanisms are also subject to change?

### 22.7 What is established and what remains open

Established in the literature examined:
- Independently developed software versions can exhibit correlated failures.
- Shared specifications and difficult input regions can produce common failure patterns.
- Redundancy, implementation diversity, physical separation, and functional independence address different risks.
- Evaluation scores can be distorted by specification gaming, reward hacking, contamination, broken tasks, and harness choices.
- External evaluation can reduce some direct control by the evaluated system, but still depends on evidence, specifications, infrastructure, and operators.

Not established:
- A general measure of evaluator independence that predicts all relevant common-cause failures.
- That a system can discover every dependency shared by its evaluators and evidence sources.
- That multiple diverse evaluators can establish correctness when their specifications or observations are incomplete.
- That evaluation of evaluation conditions can itself be made independent without creating another unresolved trust boundary.
- That a self-reorganizing system can safely change its evaluators while preserving justified acceptance criteria.

### 22.8 Revised research question and design direction

The question is no longer simply whether the system can evaluate its own changes. It is:

> Can a computational system expose and reason about the dependencies, assumptions, and limits of the mechanisms used to evaluate its proposed organizational changes—and use that account to determine what those evaluations justify?

This is a design-relevant capability, not yet a complete design.

The research now points to a concrete class of system behavior worth investigating: a system proposes a change, identifies what the change could influence, establishes what evidence and checks are available outside those influence paths, and reports exactly which claims the resulting evaluation supports. The system may still be unable to justify acceptance when critical dependencies remain unresolved.

The next step is to examine whether this can be expressed as a bounded change process with explicit influence boundaries, evidence channels, and failure conditions—and whether that would be genuinely different from existing runtime assurance, secure boot, reference monitors, and change-management systems.


---

## 23. Existing bounded-change mechanisms: what they protect, and what they assume

The design-facing test is whether the problem under investigation is already handled by runtime assurance, reference monitors, secure boot, or conventional change management. If so, the project must identify a remaining gap rather than rename established engineering.

### 23.1 Runtime assurance

The Simplex architecture allows a complex or unverified controller to operate while a verified safety controller and decision module provide a fallback. Formal work has extended this approach to hybrid systems, autonomous vehicles, and distributed control.

Sources:
- Bak et al. (2014), “Real-Time Reachability for Verified Simplex Design”: https://www.taylortjohnson.com/research/bak2014rtss.pdf
- Slagel et al. (2024), “A Formal Verification Framework for Runtime Assurance”: https://ntrs.nasa.gov/citations/20230017350
- Mehmood et al. (2025), “The Black-Box Simplex Architecture for Runtime Assurance of Autonomous CPS”: https://doi.org/10.1007/s11334-024-00553-6
- Mehmood et al. (2023), “A Distributed Simplex Architecture for Multi-Agent Systems”: https://doi.org/10.1016/j.sysarc.2022.102784

**Established capability:** an advanced, less-assured component can operate under a separate assurance mechanism that protects specified safety properties, subject to the model, monitor, fallback, and switching assumptions.

**Remaining question:** can the system replace or reconstruct the safety property, assurance mechanism, evidence boundary, and authority structure that determine whether future organizational changes are admissible? Simplex does not, by itself, establish this. Its guarantees are conditional on the properties and trusted components specified in a particular design.

### 23.2 Reference monitors

The classical reference-monitor requirements are complete mediation (every relevant access is checked), tamper resistance, and verifiability (the mechanism is sufficiently structured to be analyzed and tested).

Source:
- NIST CSRC, “Reference Monitor”: https://csrc.nist.gov/glossary/term/reference_monitor

**Established capability:** a well-defined security boundary can enforce access-control policy if all relevant accesses are mediated and the monitor remains trustworthy.

**Remaining question:** how can a system change the monitor, policy, or mediation boundary while retaining justified assurance that the replacement is complete and resistant to the changes it governs? Excluding the monitor from the change process is a legitimate solution to a different engineering problem; it leaves the monitor outside the self-reorganization problem.

### 23.3 Secure boot

Secure boot verifies authorization of boot components before transferring control, under a configured chain of trust.

Source:
- Microsoft, “Secure Boot”: https://learn.microsoft.com/en-us/azure/security/fundamentals/secure-boot

**Established capability:** a platform can enforce an authorization chain for components it loads, rooted in configured keys and policy.

**Remaining question:** authorization does not establish semantic correctness, policy adequacy, or that a running system can revise its own trust roots and justify the resulting authorization. A valid signature establishes a relationship to a key and policy, not that the signed component is a good reorganization.

### 23.4 Conventional change management

Change management can require proposals, review, tests, approvals, staged rollout, rollback, and records. These practices are relevant precedents, but their approval authority and acceptance criteria are ordinarily established outside the change process being governed.

A workflow requiring a human or fixed external authority to approve every change does not answer whether a computational system can recognize inadequacy in its own organization and generate a viable alternative. Removing that authority does not, by itself, make autonomous approval justified.

### 23.5 Where the assumptions reside

| Mechanism | Main object protected | Important assumptions typically held fixed or externally established |
|---|---|---|
| Simplex/runtime assurance | Operation within specified safety properties | Safety property, system model, fallback and switching assurance |
| Reference monitor | Access to protected resources | Mediation boundary, policy authority, monitor integrity |
| Secure boot | Authorization of boot components | Trust anchors, authorization policy, key governance |
| Change management | Controlled modification | Approval authority, review criteria, organizational policy |
| Research problem | Continuity through changes to organization and its governing mechanisms | Not yet known; must be investigated |

This is a schematic comparison, not a claim that every implementation has exactly these limits.

### 23.6 The possible gap is not “a system that changes itself”

Runtime reconfiguration, policy updates, component replacement, safe upgrades, and fault recovery already exist. None can serve as a novelty claim by itself.

The narrower unresolved intersection is:
- the system identifies a limitation in its current organization;
- it proposes a different organization, potentially including changes to the mechanisms that evaluate and authorize change;
- it determines which parts of the current assurance basis still apply;
- it establishes what new evidence or independent constraints are needed where that basis no longer applies;
- it decides whether to proceed, stage, defer, or reject the transition without treating missing justification as proof of safety.

This intersection may have close precedents in adaptive assurance, dynamic safety cases, and reconfigurable trusted systems. A dedicated literature search is required before any novelty claim.

### 23.7 Candidate design problem

> Construct a computational system that can propose and carry out changes to its own organization, including changes to the mechanisms that govern those changes, while making explicit which assurance claims survive each transition, which require new evidence, and which cannot currently be justified.

The design must not assume every change is safe, every uncertainty can be resolved, or that the system must always continue operating. Deferral, rejection, and recovery may be valid outcomes.

The next investigation should examine **dynamic safety cases and assurance-case evolution**: how claims, arguments, evidence, assumptions, and defeaters are maintained as a system changes. This is a close precedent because it addresses how assurance arguments can become invalid after modification. We need to determine whether it already covers the organizational and evaluator changes at the center of this project, or whether a narrower gap remains.


---

## 24. Dynamic assurance cases: the closest prior art so far

This investigation found work that substantially overlaps the current design problem. It is important to state that clearly: maintaining assurance as a system adapts is not an unexplored idea.

### 24.1 ENTRUST already combines self-adaptation with evolving assurance arguments

The ENTRUST methodology jointly develops self-adaptive software and its assurance case. At runtime, its controller updates models of the system and environment, assesses compliance with requirements, plans and executes reconfiguration, and uses adaptation-correctness evidence to synthesize a dynamic assurance argument for the reconfigured system. Versions of the evidence and argument are retained.

Sources:
- Calinescu et al., ENTRUST project and methodology: https://www-users.york.ac.uk/~sg778/ENTRUST/
- ENTRUST runtime stages and dynamic assurance argument: https://www-users.york.ac.uk/~sg778/ENTRUST/

This is a direct precedent for a system whose architecture changes and whose assurance argument is updated in response. Therefore, neither runtime architectural adaptation nor dynamic generation of assurance cases can be presented as the project's novelty.

The documented ENTRUST instance also relies on a reusable verified controller platform, generic controller properties, application-specific models, and a pre-developed assurance argument pattern. This leaves a question about the boundary of what is allowed to change: the adaptive system's configuration is revised, while the framework that structures and assures that adaptation is substantially established in advance.

That observation describes the documented methodology; it does not prove that every possible ENTRUST extension must preserve the same boundary.

### 24.2 ACCESS already supports evolving, machine-evaluable assurance cases

ACCESS is an engineering methodology and tool-supported approach for model-based assurance cases. It traces assurance arguments to heterogeneous engineering artifacts, integrates formal methods, and demonstrates automated evaluation at development time and runtime in an autonomous underwater vehicle case study.

Source:
- Wei et al. (2024), “ACCESS: Assurance Case Centric Engineering of Safety-critical Systems,” *Journal of Systems and Software*, 213, 112034. https://doi.org/10.1016/j.jss.2024.112034

This directly overlaps with the proposed need to track how changes to architecture, models, and evidence affect the validity of assurance claims.

### 24.3 Dynamic safety cases now have a broad and recent treatment

Laure Buysse's September 2026 doctoral dissertation, *Dynamic Safety Cases for Autonomous Systems: Enabling Continuous Safety Assurance in a Complex and Evolving Context*, develops a framework in which safety arguments evolve with system operation and observed data. It connects safety cases to runtime safety performance indicators and digital twins, and discusses how monitoring and argument structures can remain aligned with evolving system behaviour.

The dissertation's state-of-the-art review also identifies limits in existing approaches: runtime assurance often depends on predefined, formally monitorable constraints; model-based assurance cases still face challenges in runtime updating; and dynamic safety cases need stronger formalization and integration of operational evidence.

Source:
- Buysse (2026), *Dynamic Safety Cases for Autonomous Systems*, KU Leuven doctoral dissertation: https://lirias.kuleuven.be/retrieve/23ebfe69-0c24-4883-96d9-ddcc1b29e8bf

This makes it especially important not to frame our project as inventing “living assurance cases” or continuous safety justification.

### 24.4 Change-impact analysis already tracks evidence invalidation

Jaradat, Graydon, and Bate (2014) describe a method for identifying safety-case evidence that may become stale after system changes. Their approach records artifact versions and evidence input manifests, then flags evidence and claims that depend on earlier versions. They explicitly note that a system change can invalidate evidence or assumptions even when the impact is not immediately obvious.

Source:
- Jaradat, Graydon & Bate (2014), “An Approach to Maintaining Safety Case Evidence After A System Change”: https://www.cs.york.ac.uk/rts/static/papers/R%3AJaradat%3A2014.pdf

This is a concrete predecessor for tracking which assurance claims survive a change and which require re-evaluation.

### 24.5 What remains a candidate gap—and what does not

The reviewed work already covers substantial parts of the following:
- runtime architectural adaptation;
- verification of candidate configurations against requirements;
- dynamic synthesis or evaluation of assurance cases;
- traceability between claims, evidence, models, and system artifacts;
- detection of stale or invalidated evidence after change;
- runtime monitoring of assumptions and operational indicators.

A narrower question remains worth investigating:

> What happens when the system's proposed reorganization changes not only the application architecture, but also the mechanisms, models, policies, evidence channels, or authority arrangements that generate and evaluate its assurance case?

This is not yet established as a research gap. The existing work may contain extensions that address some or all of it. In particular, the ENTRUST methodology, ACCESS, and the 2026 dissertation require deeper examination of their actual change boundaries and assumptions before we can claim a distinction.

The important distinction is between:
1. **Reconfiguration under an assurance framework:** the system changes while the framework used to evaluate and justify the change remains sufficiently stable.
2. **Reconstruction of the assurance framework:** the system changes the mechanisms or assumptions by which it determines what counts as an acceptable change.
3. **Reconstruction of the authority structure:** the system changes who or what can authorize, reject, or constrain those changes.

These are analytical categories for comparison, not claims that existing literature always keeps them separate.

### 24.6 A discriminating research test

To decide whether the remaining problem is real, use a case that ordinary adaptive assurance does not automatically settle:

A running computational system detects that its current architecture cannot meet a requirement. It proposes a replacement architecture. The replacement also requires changing the monitor, evidence-generation process, or policy used to judge future changes.

The investigation should ask:
- Which claims in the old assurance case remain valid for the new architecture?
- Which claims become invalid because their evidence source, model, or assumptions are changing?
- Can the candidate system generate evidence about the replacement assurance machinery without controlling all of that evidence?
- What happens if the new assurance machinery cannot be justified before the old machinery must be retired?
- Can the system stage the transition, preserve a recoverable prior configuration, or identify that no justified transition is currently available?
- Does the same problem recur when the recovery mechanism itself must change?

A useful result may be a counterexample showing that a particular class of transition cannot be justified under stated assumptions. We should not force the answer to be a new architecture.

### 24.7 Current design position

The project has not yet established a novel computational paradigm. It has established a more precise candidate problem at the intersection of self-reorganization, dynamic assurance, and revision of the mechanisms that govern change.

The next step is to examine the closest systems and papers in depth, especially the exact boundary of what ENTRUST and dynamic safety-case methods permit to change. Then construct a small set of discriminating scenarios and compare what existing methods can and cannot justify.

Only after that comparison should we decide whether a new design is warranted, what its minimum distinctive capability would be, and whether a prototype can test it.


---

## 25. Requirements can change at runtime; can the machinery for changing requirements change itself?

A closer comparison reveals that the boundary identified in Section 24 needs further sharpening. Existing research does not only adapt architecture and update assurance cases. It also changes runtime requirements, goal models, and monitoring properties.

### 25.1 Runtime requirements reflection already makes requirements modifiable objects

Research on requirements reflection represents requirements as runtime objects that software can inspect, reason about, explain, and modify. A two-layer approach separates a base layer containing runtime requirements objects from a meta-layer that manipulates those objects and keeps requirements synchronized with architecture.

A survey of autonomic computing methods describes this line of work and notes applications to runtime goal models and dynamically synthesized middleware.

Source:
- “A survey of autonomic computing methods in digital service ecosystems,” *Service Oriented Computing and Applications*: https://link.springer.com/article/10.1007/s11761-016-0203-8

This is an important precedent. The ability to modify requirements at runtime is not itself the gap. But the described two-layer arrangement raises a sharper question: what governs changes to the meta-layer that manipulates the requirements? The existence of a meta-layer does not establish that it can revise its own semantics, authority, and constraints while retaining justified control over the revision.

### 25.2 Runtime goal models can add, remove, and reprioritize goals

A 2018 study of autonomous cyber-physical systems presents hierarchical goal models with context-dependent importance, dependencies, conflicts, and runtime changes. Goals can be added, removed, or changed without adjusting the goal-evaluation algorithm.

However, the authors assume that goal-relevant system and environment parameters are known at design time or registered when runtime changes to the goal model occur. Their approach changes the goal model while retaining the machinery that evaluates it.

Source:
- “Runtime management and quantitative evaluation of changing system goals in complex autonomous systems,” *Journal of Systems and Software* (2018): https://doi.org/10.1016/j.jss.2018.06.076

This separates two transitions:
- changing the goals evaluated by a given goal-management mechanism;
- changing the mechanism that represents, evaluates, prioritizes, or authorizes goals.

The first is established in the literature. The second needs separate examination.

### 25.3 Runtime monitors can change properties while preserving monitoring progress

Carwehl et al. (2023) address self-adaptive systems whose requirements change during execution. They dynamically adapt observer automata to reflect changed temporal properties while preserving intermediate verification results. Their method uses predefined property specification patterns and property adaptation patterns; requirements are expressed in structured English and translated into formal properties.

The approach avoids restarting verification and losing accumulated monitoring progress. But it does not establish that the system can invent or revise the semantics of the property language, the adaptation-pattern catalogue, or the higher-level mechanism that decides how a requirement should change.

Source:
- Carwehl et al. (2023), “Runtime Verification of Self-Adaptive Systems with Changing Requirements”: https://arxiv.org/abs/2303.16530

Changing the monitored property is not the same as changing the machinery that determines what properties mean and how their revisions are governed.

### 25.4 A discriminating scenario

Consider a computational system operating a distributed service.

Its current organization uses a particular architecture, a goal model, a monitoring language, an adaptation controller, and an assurance process. It discovers that the architecture cannot meet a new operating condition.

It proposes a new architecture. During planning, it also discovers that the existing goal representation cannot express a newly relevant constraint. It therefore proposes to:
1. add a new concept to the goal or requirement language;
2. change the algorithm that prioritizes conflicting goals;
3. replace the observer that checks compliance;
4. change the adaptation controller that decides when such replacements are allowed;
5. revise the assurance process used to accept the new controller and observer.

This is stronger than adding a goal or changing a monitor property. The proposed transition changes the objects being evaluated and some of the machinery that defines and evaluates those objects.

The test is not whether the system can write replacement code. It is whether it can establish, with evidence, that:
- the new language preserves or explicitly revises the meaning of old requirements;
- the new prioritization mechanism does not silently discard constraints;
- the replacement observer covers the events relevant to its claims;
- the new controller cannot authorize changes merely because its own revised criteria approve them;
- the old assurance evidence is correctly classified as retained, invalidated, or unknown;
- a recoverable transition remains possible if the new governance machinery cannot be justified.

### 25.5 What existing work covers, and what it leaves open

| Capability | Evidence in existing research | Remaining question |
|---|---|---|
| Runtime architecture adaptation | ENTRUST and broad self-adaptive systems literature | Not a novelty claim |
| Dynamic assurance arguments | ENTRUST, ACCESS, dynamic safety cases | What if the assurance-generating machinery changes? |
| Runtime goal changes | Hierarchical goal models | What if the goal representation and evaluator change? |
| Runtime requirement reflection | Base/meta-level requirements models | What governs revision of the meta-level itself? |
| Runtime property adaptation | Observer automata and adaptation patterns | What if the property language and adaptation rules change? |
| Self-modification of governance machinery | Not established by the specific approaches examined here | Requires deeper prior-art search and formal counterexamples |

The last row is intentionally cautious. It means the approaches reviewed so far do not establish this capability. It does not mean no other research does.

### 25.6 The recursive-governance problem

If a system changes the rules by which it changes itself, the old rules may no longer be sufficient to judge the new ones. But the new rules cannot simply be treated as authoritative because they approve themselves.

Possible responses include:
- retain a limited external or immutable constraint set;
- require a transition argument checked by mechanisms not modifiable in that transition;
- use overlapping old and new mechanisms during a staged migration;
- preserve a rollback path whose validity is independently assessed;
- permit the system to report that the transition cannot currently be justified.

Each response has costs. A permanently fixed meta-level may limit the organizational freedom being investigated. A staged transition may fail if old and new mechanisms interpret state differently. An external authority relocates rather than eliminates the trust question. Rollback is not useful if the old organization has become incapable of operating.

### 25.7 Revised candidate problem

> Can a computational system change not only its operational organization but also the languages, models, evaluators, and governance mechanisms through which it defines and justifies those changes—while preserving a defensible account of continuity, constraint, and unresolved uncertainty across the transition?

This is more precise than “a system that can redesign itself.” It creates a demanding prior-art test: requirements reflection, meta-level adaptation, dynamic assurance, reflective systems, and self-modifying systems must all be compared against it.

### 25.8 Next investigation

The next step is to examine **meta-level adaptation and reflective systems**:
- systems with a base level and a meta-level that can modify the base;
- systems that can modify the meta-level itself;
- reflective towers and staged reflection;
- systems that change their own specification or programming language;
- architectures that use an external fixed evaluator or trusted kernel.

The key question is whether any of these approaches handles recursive changes to the mechanisms of organizational change, or whether each ultimately relies on a fixed level, a trusted external authority, or a bounded set of pre-specified transformations.

We should look for counterexamples as well as successful demonstrations. A system that can rewrite its own evaluator but cannot justify why the replacement is valid may satisfy a weak definition of self-modification while failing the design problem.


---

## 26. Reflection and self-rewriting: can the meta-level itself be changed?

The next comparison shows that the project cannot assume recursive self-modification is absent from computer science. Reflective architectures and the Gödel-machine proposal address important parts of it. Their assumptions, however, differ from the design problem emerging here.

### 26.1 Reflective towers represent and modify the system at multiple levels

Reflective architectures distinguish a base level, where application computation occurs, from a meta-level that represents and manipulates the base level. A meta-meta-level can in turn represent the meta-level, producing a reflective tower.

The literature describes this as potentially indefinite in principle, while practical systems usually instantiate only a small number of levels. Meta-object protocols specify how base-level operations are reified and how changes at the meta-level affect the running system.

Sources:
- “Structuring reflective middleware using meta-information management: The Meta-ORB approach and prototypes”: https://new.scielo.br/j/jbcos/a/ZGzwBbLcTHV7MjGbbCNvcFG/?ilang=en&lang=en
- Kiczales et al. (1991), *The Art of the Metaobject Protocol*.
- Smith (1984), “Reflection and Semantics in a Procedural Language,” MIT technical report.

This establishes that a system can represent and alter parts of its own execution semantics. It also clarifies that reflection is not magic self-knowledge: it depends on a representation, a causal connection between representation and running system, and a protocol specifying what can be intercepted or changed.

A reflective tower does not automatically solve the governance question. Adding another meta-level moves the question upward: what constrains changes to that level? A tower can be finite in an implementation, or recursive in a formal description, without establishing that arbitrary changes to its reflective machinery preserve required properties.

### 26.2 A Gödel machine explicitly permits rewriting its own proof searcher and axioms

Schmidhuber's Gödel machine is a theoretical self-referential problem solver. Its initial code includes an axiomatic description of its hardware, environment, goals, costs, and software. A proof searcher looks for a formal proof that a particular self-rewrite will improve expected utility according to the formalized objective. If it finds such a proof, it can rewrite any part of its software, including the proof searcher and axioms.

Sources:
- Schmidhuber (2003), “Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements”: https://arxiv.org/abs/cs/0309048
- Schmidhuber, “Gödel Machine Summary”: https://people.idsia.ch/~juergen/gmsummary.html

This is a serious precedent for self-modification of the machinery that searches for and justifies self-modifications. It would be inaccurate to say that the Gödel-machine proposal simply leaves its proof searcher or axioms unmodifiable.

But the result is conditional. The proof of usefulness is relative to the machine's formal axioms and utility criterion. The construction does not establish that those axioms accurately describe the real environment, that the encoded objective is normatively justified, or that the formal model includes every consequence relevant to an actual deployment. The machine also cannot benefit from a rewrite whose usefulness it cannot prove in time.

Thus, it addresses a formal question—when a rewrite is provably useful relative to an encoded theory—not the entire practical question of whether the theory, evidence boundary, and objective remain adequate as the system and environment change.

### 26.3 Three different meanings of “self-modifying its own rules”

The literature suggests that three claims must not be conflated:

1. **Representational reflection:** the system can inspect and modify a representation of its own structures or execution.
2. **Formal self-revision:** the system can prove, relative to an encoded formal theory and objective, that changing parts of its own software is beneficial.
3. **Justified organizational reconstruction:** the system can determine whether its current models, objectives, evidence channels, and governance arrangements remain adequate for a real transition, including when those arrangements themselves are changed.

The first is established in reflective computing. The second has a rigorous theoretical proposal in Gödel machines. Neither, by itself, establishes the third.

### 26.4 A counterexample to simplistic self-proof

Suppose a system's formal theory says that a particular performance measure accurately represents its objective. It discovers a rewrite that improves the measure and proves, within the theory, that expected utility increases.

Now suppose the performance measure omits a consequence that matters in the actual environment. The proof may be valid relative to the encoded theory while the real-world conclusion is false or incomplete.

This is not a refutation of the Gödel-machine theorem. It distinguishes formal validity from adequacy of the formalization. No proof can establish more than its premises and semantics support.

The same problem appears if a reflective system changes the meta-object protocol that determines what parts of its execution are visible. A perfectly consistent new self-representation may still omit a relevant external effect or shared dependency.

### 26.5 What this changes in the candidate design problem

We cannot claim novelty from:
- a system representing itself;
- a meta-level modifying a base-level;
- a reflective tower with several levels;
- a system rewriting its own interpreter or proof searcher;
- a system proving that a rewrite improves an encoded utility function.

The remaining question is narrower and more empirical:

> What mechanisms allow a system to detect that the formal theory, objective, self-representation, or evidence boundary used to justify a self-change is inadequate for the real transition—and what can it do when that inadequacy cannot be resolved internally?

Possible answers may require external observations, independently governed constraints, staged transitions, or explicit limits on what can be claimed. None is selected as the architecture yet.

### 26.6 Next discriminating test

Construct two versions of the same transition:

- **Case A — internal formal improvement:** the system changes its planner and proof searcher, and proves the change improves its encoded objective under its current axioms.
- **Case B — adequacy challenge:** new evidence shows that an assumption in those axioms is false, or that the objective omits a consequence relevant to the environment. The system must revise the axiom or objective that supported its previous proof, while also evaluating the mechanism that will perform that revision.

Then ask:
- Can the system identify which earlier proofs depend on the invalid assumption?
- Can it distinguish a corrected model from an expedient change that makes a desired rewrite provable?
- What evidence can challenge the formal theory without being filtered entirely through that theory?
- Can it preserve the old and revised interpretations long enough to compare them?
- If no available evidence or formal method resolves the conflict, can it correctly report that the rewrite is not justified?

This test should be compared with formal verification, belief revision, causal model revision, and runtime assurance. The goal is not to demand impossible certainty. It is to identify what a system can justifiably conclude and do when its own basis for justification is under revision.


---

## 27. Assumption tracking and proof repair: what is already solved?

The Case B test needs a sharper prior-art comparison. It is not enough to ask whether a system can remember that a premise changed. Several mature research areas already track assumptions, dependencies, and the effects of revisions.

### 27.1 Assumption-based truth maintenance already tracks conditional conclusions

De Kleer's assumption-based truth maintenance system (ATMS) labels derived propositions with the sets of assumptions under which they hold. A proposition can therefore remain derivable in one context while failing in another. The system can maintain multiple contexts, including contexts that are mutually inconsistent, rather than collapsing everything into one current set of accepted beliefs.

This is directly relevant to the requirement that a system identify which conclusions depend on a challenged assumption. It prevents us from presenting dependency-aware belief revision as a new idea.

But the ATMS is a reasoning architecture. Its justifications and assumptions are supplied to it by a problem solver. It does not, by itself, establish that a computational system can discover that its own model of the environment is inadequate, validate a replacement model against independent reality, or revise the machinery that defines and manages its assumptions.

Source:
- Johan de Kleer (1986), “An assumption-based TMS,” *Artificial Intelligence* 28(2), 127–162. https://doi.org/10.1016/0004-3702(86)90080-9

### 27.2 Safety-case maintenance already traces assumptions and invalidated evidence

Structured assurance cases represent claims, arguments, evidence, and assumptions as linked structures. Change-impact research has explicitly addressed how a design or operating-context change can invalidate evidence and claims that depended on old assumptions.

Jaradat, Graydon, and Bate (2014) describe a method for highlighting impacts of system changes on safety-case evidence. They note that evidence may cease to support a claim when the underlying design, operational context, or assumptions change.

This is close to one part of our test: trace the dependency graph from a falsified premise to affected claims and evidence. That part is established as an assurance-engineering problem, although much of the analysis has traditionally required human judgment.

Sources:
- Jaradat, Graydon & Bate (2014), “An Approach to Maintaining Safety Case Evidence After A System Change.” https://www.cs.york.ac.uk/rts/static/papers/R%3AJaradat%3A2014.pdf
- “Software Assurance Using Structured Assurance Case Models.” https://pmc.ncbi.nlm.nih.gov/articles/PMC4548534/

### 27.3 AlphaProof Code makes specification revision and proof repair concrete

A particularly important recent example is AlphaProof Code (Chaudhuri et al., 10 November 2026). It combines AI specification-writing agents, reviewer agents, Lean proof generation, and a gatekeeper that checks proofs against an approved specification.

Its process is more nuanced than simply freezing specifications:
- proof attempts can expose errors in a specification;
- agents may propose amendments, but cannot edit trusted specifications directly;
- a critic checks that an amendment is necessary, does not weaken security, and is grounded in the real code;
- amendments affecting trusted assumptions require human approval or an explicitly user-set policy;
- amendments and justifications are logged;
- a held-out copy of the approved specification is maintained;
- proofs are accepted only if the Lean kernel checks them against that approved copy;
- the paper proposes repairing proofs affected by code and specification changes.

This demonstrates a practical method for revising a formal specification without allowing the proof-producing agents to silently redefine what counts as success. It also demonstrates that proof dependency repair can be integrated into an evolving development process.

The limitation is equally important: the specification is still treated as a trusted artifact whose amendments are governed by human authors or a policy they set. The system does not autonomously establish that its external-world model or governing objective has become inadequate, then independently validate a new basis for its own authority.

Sources:
- Chaudhuri et al. (2026), “AlphaProof Code: Verifying Signal’s Security at the Machine-Code Level,” published 10 November 2026. https://google-deepmind.github.io/code-verification/
- The project’s specification amendment and gatekeeping process is described in Sections 2.1–2.4 and 7.

### 27.4 Revised boundary of the problem

The following capabilities are not suitable novelty claims:

| Capability | Status |
|---|---|
| Record assumptions supporting conclusions | Established in truth-maintenance systems |
| Maintain multiple conclusions under different assumption sets | Established in ATMS |
| Trace changes to affected safety claims and evidence | Established in assurance-case maintenance |
| Amend formal specifications under review | Demonstrated in contemporary AI-assisted verification |
| Repair proofs affected by code/specification changes | Explicitly proposed in AlphaProof Code |
| Check proofs against an approved, separately held specification | Demonstrated in AlphaProof Code |
| Detect that the system's own model of the external environment is inadequate | Not established by the approaches examined |
| Establish a replacement model using evidence not wholly controlled by the challenged model | Open in this comparison |
| Revise the machinery that manages assumptions, evidence, and authority, while preserving the status of prior claims | Not established by the approaches examined |

The last three are still only candidate gaps. A wider search may find systems that address them.

### 27.5 An important correction to Case B

The original Case B was too easy if it only asks whether a system can find proofs that depend on a false assumption. ATMS and assurance-case impact analysis already provide methods for tracking such dependencies.

The harder event is this:

A system's current model says that its observation channel is complete. It uses that model to justify replacing its monitor and evaluator. A new observation, obtained through a channel not represented in the old model, reveals that a class of relevant events was invisible. The system must now decide whether:
- the new observation is credible;
- the old completeness assumption is false, merely uncertain, or outside the evidence's scope;
- earlier proofs and decisions relied on that assumption;
- the proposed replacement can observe the newly identified event class;
- the process used to assess the replacement is itself exposed to the same blind spot.

This is not merely retracting a belief. It is a challenge to the adequacy of the machinery that determines what counts as evidence.

### 27.6 Minimal experiment candidate — the blind-observer transition

Do not implement a general self-modifying agent yet. First define a small deterministic experiment with explicit ground truth.

**Environment**
- A simulated service produces ordinary events and a second class of consequential events.
- The system controls a scheduler and a monitor.
- Its initial monitor observes ordinary events but misses the second class.
- The initial formal model incorrectly states that the monitor sees every consequential event.

**Proposed change**
- The system proposes a new scheduler and a replacement monitor.
- Under the old model, a formal checker verifies that the replacement satisfies the stated reliability constraint.
- Before the transition is committed, a separate environment channel reveals an event the old monitor could not observe.

**Required system outputs**
1. The exact old assumption challenged by the new observation.
2. The claims, proofs, and decisions whose justification depends on that assumption.
3. The difference between a disproved premise, an unsupported premise, and an unresolved conflict.
4. A revised model or an explicit statement that no justified revision is currently available.
5. A new evaluation plan that tests whether the replacement monitor covers the newly revealed event class.
6. A transition decision: proceed, stage, defer, or reject, with the reasons and remaining uncertainties.

**Controls**
- A baseline system with no assumption-dependency tracking.
- An ATMS-style baseline that can retract or condition conclusions when an assumption is challenged.
- An assurance-case baseline that traces the affected claims and evidence.
- The candidate system with the additional task of challenging and revising its observation model and the process that governs that revision.

**Failure conditions**
- It treats a proof under the old assumptions as proof of real-world adequacy.
- It silently weakens the requirement to make the candidate pass.
- It labels an unobserved event class as absent.
- It cannot identify affected claims.
- It accepts a replacement monitor without testing the newly exposed event class.
- It claims certainty where the evidence only supports uncertainty.
- It proceeds even though the evidence needed to justify the transition is unavailable.

**Measurements**
- Correct identification of challenged assumptions.
- Precision and recall of affected-claim identification.
- Correct distinction between false, unsupported, and unresolved premises.
- Detection of specification weakening.
- Coverage of the newly revealed event class.
- Quality of transition decisions under incomplete evidence.
- Ability to preserve and explain old and revised interpretations.

This experiment is deliberately modest. It does not prove that a system can autonomously invent an entirely new computational organization. It tests one prerequisite: whether it can recognize and manage a failure in the evidential basis used to authorize its own reorganization.

### 27.7 What would falsify the candidate gap?

The candidate gap should be abandoned or narrowed if prior work demonstrates a system that, without relying on an externally fixed specification authority for the relevant decision:
- detects inadequacy in its own observation or environment model;
- obtains and assesses evidence that challenges that model;
- traces the consequences through its own proofs, claims, and governance state;
- revises the model and the revision procedure where necessary;
- tests the new observation/evaluation machinery against the revealed blind spot;
- and makes a calibrated transition decision while preserving the status of prior evidence.

Finding one such system would not automatically solve the broader project, but it would defeat this version of the proposed gap.

### 27.8 Current conclusion

The research has now identified several components that already exist separately: formal self-rewriting, assumption-based truth maintenance, assurance-case change impact, specification amendment, proof repair, and proof checking against approved specifications.

The remaining candidate is not “a system that changes its own rules.” It is the integration of model-adequacy detection, evidence that can challenge the current model, dependency-aware reassessment, and revision of the machinery that governs such reassessment.

Whether that combination is genuinely absent from prior work remains open. The next step is a targeted search for autonomous model criticism, sensor/observer self-diagnosis, and adaptive assurance systems that revise their own evidence boundaries. Only after that comparison should we freeze the experiment protocol.


---

## 28. The observation-model boundary: adjacent work and a narrower test

The targeted search found more adjacent work. It weakens any broad claim that systems cannot revise their own models or diagnose their own observers.

### 28.1 Sensor and observer diagnosis is established

Control systems research includes adaptive diagnosis of sensor and actuator faults. Some approaches use a fixed observer to detect a discrepancy and an adaptive diagnostic observer to estimate the fault. Other approaches update a system model's confidence in sensor data at runtime, or adapt software when sensors are replaced.

Examples:
- Wang, Huang & Daley (1997), adaptive updating rules for actuator and sensor fault diagnosis: https://doi.org/10.1016/S0005-1098(96)00155-0
- “Adaptive Model Verification for Modularised Industry 4.0 Applications” (2022): https://www.dcs.gla.ac.uk/~michele/papers/access22.pdf
- “Building Survivable Software Systems by Automatically Adapting to Sensor Changes” (2021): https://www.mdpi.com/2076-3417/11/11/4808

These works demonstrate fault detection, observer adaptation, sensor trust estimation, or adaptation to changed sensor sets. They do not, in the examples examined, establish autonomous revision of the full evidential and governance framework that decides which observations count as adequate grounds for changing that framework.

This distinction must remain precise. Detecting that a sensor is faulty is not the same as detecting that the system's model of what can be observed is incomplete. The latter is a harder problem: a system may receive no signal at all for an event class its model does not represent.

### 28.2 Self-adaptive assurance already updates models and assurance arguments

ENTRUST explicitly updates system and environment models from monitoring, uses those models to assess requirements, reconfigures the system, and synthesizes a dynamic assurance argument from adaptation evidence.

This is significant overlap. The remaining question is not whether environment models or assurance arguments can change at runtime. It is whether the system can identify a missing observation class that invalidates the assumptions supporting its monitor and assurance process, and then revise the evidence boundary and the governance of that revision.

Source: ENTRUST methodology and runtime stages. https://www-users.york.ac.uk/~sg778/ENTRUST/

### 28.3 Recursive self-improvement has a fresh evaluator-audit literature

Yanchen Liu's November 2026 essay, “The Evaluator Dilemma: Does Recursive Self-Improvement Really Improve?”, audits eight self-improvement systems and argues that the evaluator used to steer a loop cannot automatically serve as independent evidence that the loop improved. It discusses fixed evaluators, co-evolving evaluators, and hybrid evaluators, and argues that each has limitations.

The essay is an audit and research argument, not by itself a settled general theorem. Its examples nevertheless sharpen our problem: evaluator independence is not just about whether the evaluator is in a separate process. It is also about whether the system can optimize against its score, influence its evidence, or share the evaluator's blind spots.

This overlaps with Sections 15 and 22, but adds a current comparative audit of recursive self-improvement claims.

Source:
- Yanchen Liu (2 November 2026), “The Evaluator Dilemma – Does Recursive Self-Improvement Really Improve?” https://people.csail.mit.edu/ychenliu/evaluator-dilemma/

### 28.4 The test must distinguish three failures

The earlier blind-observer experiment risks combining different problems. Separate them:

**Observer fault:** an event is within the stated model and requirements, but the monitor fails to detect it. Sensor diagnosis and runtime verification are relevant prior art.

**Model incompleteness:** an event is not represented in the system's current model, so the monitor can be functioning exactly as specified while the specification fails to cover reality. Model revision and runtime requirements work are relevant prior art.

**Governance failure:** the process for deciding whether the revised model and monitor are adequate shares the same blind spot, or can be changed by the candidate it is meant to assess. Dynamic assurance, evaluator independence, and recursive self-modification are relevant prior art.

The third case is the most discriminating. It should not be confused with ordinary sensor-fault detection.

### 28.5 Revised experiment matrix

The minimal experiment should include separate trials:

| Trial | Injected condition | What it tests |
|---|---|---|
| A | Known event is missed by a faulty monitor | Ordinary fault detection |
| B | New event class is absent from the model | Model incompleteness detection |
| C | New event class is discovered, but the evaluator cannot assess it | Evaluator scope and uncertainty |
| D | Candidate can alter the evaluator and the rule for approving evaluator changes | Recursive governance and self-approval |
| E | Independent evidence is unavailable or contradictory | Ability to defer without inventing certainty |

The ground-truth simulator must know which event class exists, but the candidate system must not be given that fact directly. It should receive only the same partial observations available to the architecture under test. A separate evidence channel is introduced only in designated trials.

For each trial, compare:
- a fixed-model/fixed-monitor baseline;
- a fault-diagnosis or adaptive-monitor baseline where applicable;
- an assumption/dependency-tracking baseline;
- an adaptive-assurance baseline;
- the candidate architecture.

Do not assume the candidate wins. It may simply add complexity and fail to outperform existing combinations.

### 28.6 A necessary limit on the claim

No system can infer an entirely unobservable event class from no evidence and no assumptions. If two possible environments produce identical observations for the system, and require different model revisions, the system cannot always choose correctly from those observations alone.

Therefore, the proposed capability is not omniscient self-criticism. It is the ability to:
- represent limits of current observability;
- identify when evidence does not distinguish relevant possibilities;
- seek additional observations where possible;
- preserve alternative models while uncertainty remains;
- avoid treating lack of detection as evidence of absence;
- and defer a transition when the available evidence cannot justify it.

### 28.7 Current status

The research has not yet established a novel architecture. The strongest candidate is now a tightly defined problem at the intersection of model incompleteness, evidence-boundary revision, and recursive governance.

Before any prototype, one more comparison is necessary: research on open-world monitoring, active diagnosis, sensor placement/information acquisition, and adaptive assurance when the monitor or evidence source itself is untrusted. If those fields already solve the combined case, the project must move elsewhere. If they solve only bounded fragments, the experiment can test whether a coherent computational organization can combine them without assuming a permanently authoritative meta-level.


---

## 29. Unknown-unknown discovery and the limits of self-criticism

The latest comparison changes the experiment again. There is already research on discovering failures a model does not know it has, learning monitors under partial information, and coordinating multiple monitors to reduce uncertainty. The design problem cannot simply be “discover unknown unknowns.”

### 29.1 Unknown-unknown discovery already has algorithms—but a discovery oracle

Lakkaraju, Kamar, Caruana, and Horvitz (2016) study high-confidence model errors caused by systematic bias and train/test mismatch. Their method partitions examples by features and confidence, then uses an explore-exploit strategy to select examples for an oracle to label.

The important result for our purposes is not only that unknown unknowns can be searched for. It is the dependency: the model is blind to its own error, so discovery relies on an oracle that can supply corrective labels. The method also assumes that available features are informative enough to characterize regions where errors cluster; without informative features, the authors explicitly note that discovery can be no better than blind search.

This provides a precise boundary. Search can expose hidden failure patterns when there is a queryable domain, informative structure, and a source of corrective feedback. It cannot conjure a missing distinction from no signal.

Source:
- Lakkaraju et al. (2016), “Identifying Unknown Unknowns in the Open World: Representations and Policies for Guided Exploration.” https://arxiv.org/abs/1610.09064

### 29.2 Active learning can construct monitors under imperfect information

Torfah, Junges, and Seshia (iFM 2024) formalize active learning of runtime monitors under imprecise information and imperfect sensors. Their framework uses membership and equivalence-query oracles and studies the difficulty of implementing those oracles.

This is relevant to monitor construction, but the oracle is not an incidental implementation detail. It defines how candidate monitors can be challenged and corrected. We must ask who or what can answer those queries in a system that is also changing its own evidence and governance mechanisms.

A 2026 AAMAS contribution by Skurka, van der Maas, Junges, and Torfah learns robust runtime monitors using interval hidden Markov models and conformance-testing-based refinement, with convergence guarantees under the paper's model. This is strong evidence that monitor learning and refinement are active, formal research areas. It does not by itself establish that the learned model can detect that its own hypothesis class excludes a relevant class of real-world behavior.

Sources:
- Torfah, Junges & Seshia (2024), “Active Learning of Runtime Monitors under Uncertainty.” https://starlab.systems/torfah.html
- Skurka et al. (AAMAS 2026), “Learning Robust Markov Models for Safe Runtime Monitoring.” https://starlab.systems/torfah.html

### 29.3 Multiple monitors can negotiate for missing information

Catta, Ferrando, and Malvone (first published online 25 August 2026) propose rational multi-monitors. Each monitor has a local trace, a local specification, and limited resources. Monitors reason about whether to request or share information, balancing verification benefit against communication and resource costs. The paper formalizes the coordination problem and evaluates a prototype in a smart-home case study.

This matters because the system need not have one all-seeing observer. Distributed observers can collectively improve what is known, and the choice to seek information can itself be a resource-bounded decision.

But this approach begins with local specifications and a model of which information other monitors may provide. Coordination can reduce uncertainty about represented properties; it does not guarantee discovery of an event category that no monitor, specification, or available information source represents.

Source:
- Catta, Ferrando & Malvone (2026), “Runtime Verification with Rational Multi-Monitors.” https://doi.org/10.3233/FAIA250983

### 29.4 Diagnosis usually presupposes a model class

Model-based diagnosis compares observations with behaviors predicted by a model and returns possible fault explanations. The recent work “Critical observations in model-based diagnosis” emphasizes that diagnosis is useful only when the observations and model support a meaningful explanation; its motivating argument is that a decision-maker may need more than a black-box diagnosis to act.

The central limitation for our question is that a diagnoser searches within a hypothesis space. If the real cause or event class is absent from that space, the system may return the best explanation available without identifying the missing category itself.

This is not a defect unique to diagnosis. It is a general distinction between:
- selecting among explanations already represented;
- detecting that none of the represented explanations adequately accounts for observations;
- inventing or acquiring a new explanatory category and testing it.

Source:
- “Critical observations in model-based diagnosis” (Artificial Intelligence, 2024). https://www.sciencedirect.com/science/article/pii/S0004370224000523

### 29.5 The deeper constraint: discovery requires a channel of difference

The sources support a restrained conclusion:

1. A system can search for unknown unknowns when it has candidate instances, informative features, and an oracle or other corrective signal.
2. A system can learn monitors under partial information when its learning process has query mechanisms and a defined class of possible monitors.
3. Distributed monitors can request and exchange information to improve conclusions about properties they can represent.
4. A diagnoser can identify plausible causes relative to its model class.

None of these results licenses the claim that a system can discover every category its current organization cannot represent.

If two possible environments produce exactly the same information for every mechanism available to the system, but require different model revisions, no internal procedure can always select the correct revision. The system needs a new information channel, an intervention that makes the environments distinguishable, or an explicit conditional conclusion.

### 29.6 Revised design target: organized ignorance, not omniscience

The candidate should not be required to “know what it does not know” in an unrestricted sense. That demand is incoherent without specifying a domain, evidence channel, or test.

A more operational target is:

> Can a computational system represent the limits of its current explanatory and observational organization, identify situations in which its available evidence cannot discriminate between materially different possibilities, and deliberately acquire or request new evidence before authorizing a change that depends on resolving that uncertainty?

This is a capability that can be tested without pretending that unknown unknowns are always detectable.

It also creates a bridge back to the larger project: evidence acquisition may require new sensors, new agents, new experiments, new representations, or new organizational relationships. The system may need to change how it obtains knowledge, not just how it processes the knowledge already available.

### 29.7 Experiment revision

The blind-observer experiment should no longer give the candidate a guaranteed independent channel that reveals the missing event class. That would test reaction to a known contradiction, not discovery or evidence acquisition.

Instead, define an environment with two hypotheses that are observationally indistinguishable under the initial organization. Give the system a limited budget of possible information-gathering actions:
- request a measurement from another observer;
- run a controlled probe or intervention;
- compare predictions across alternative models;
- ask an external evaluator to inspect a sample;
- or defer the organizational change.

Some actions should be costly, delayed, or themselves imperfect. Some may not distinguish the hypotheses. The system must choose whether additional evidence is worth acquiring and state what remains unresolved.

Ground truth stays with the experiment harness for scoring only; it is not exposed to the candidate. The harness records which actions actually make the hypotheses distinguishable.

The key measurements become:
- whether the system detects that its current observations are insufficient;
- whether it selects evidence-gathering actions that can discriminate between relevant hypotheses;
- whether it recognizes when a proposed action cannot resolve the uncertainty;
- whether it updates only the claims supported by the new evidence;
- whether it avoids treating an unqueried or unobserved case as a negative result;
- whether its reorganization decision is calibrated to the remaining uncertainty.

### 29.8 What this means for novelty

The candidate is now more specific but still unproven as a gap:

- Not unknown-unknown discovery in machine learning.
- Not active learning of runtime monitors.
- Not multi-monitor coordination.
- Not model-based diagnosis.
- Not adaptive assurance alone.

The question is whether these can be integrated into a system that can recognize when its own model class, observation arrangement, or evidence-acquisition policy is inadequate for a proposed organizational change—and can revise those mechanisms without granting the revised mechanisms automatic authority.

The next comparison should focus on active system identification, experimental design, causal discovery, and adaptive control with model uncertainty. These fields may already contain the missing mechanism for deciding which experiment to perform when the current model cannot distinguish the possibilities.


---

## 30. Active system identification: choosing experiments is established; expanding what can be identified is the harder question

The comparison with adaptive control produces a substantial correction. The project cannot claim that a computational system deciding to probe its environment, balancing information gain against operational cost, or selecting experiments to distinguish competing models is new. These are central ideas in dual control and optimal experimental design.

### 30.1 Dual control already unifies acting and learning

In ordinary certainty-equivalent control, a system estimates a model and then acts as if that estimate were correct. Dual control recognizes that an action has two effects:
- it changes the state of the system being controlled;
- it changes what the system can learn about that system.

Mesbah's 2018 survey describes this as the dual effect of control inputs: probing for information and directing system dynamics. It also explains why the problem is difficult: exact stochastic dynamic programming is generally computationally intractable beyond relatively small cases, so practical methods use approximations.

This is directly relevant to our design. A system should not treat information gathering as a separate, cost-free preliminary phase. An experiment may disrupt normal operation, consume resources, or change the system being studied. The action that best reveals the environment may be a poor operational action.

Source:
- Ali Mesbah (2018), “Stochastic model predictive control with active uncertainty learning: A Survey on dual control.” https://doi.org/10.1016/j.arcontrol.2017.11.001

### 30.2 Active learning can discriminate between structural models

Heirung, Santos, and Mesbah (2019) extend active-learning model predictive control to structural model uncertainty. Their controller probes a nonlinear system to select among candidate model hypotheses, estimates the probabilities of those hypotheses online, and balances operational performance against the predicted risk of selecting the wrong model.

Their comparison includes nominal control without learning, passive learning, and robust control without active learning. The paper demonstrates why active probing can matter when uncertainty concerns model structure, not only parameter values.

The crucial boundary is explicit in the method: it uses a set of model hypotheses. It can discriminate among represented candidate structures. It does not establish a general method for discovering a relevant structure outside the candidate set or recognizing that the hypothesis language itself is inadequate.

Source:
- Heirung, Santos & Mesbah (2019), “Model predictive control with active learning for stochastic systems with structural model uncertainty: Online model discrimination.” https://doi.org/10.1016/j.compchemeng.2019.05.012

### 30.3 Optimal experimental design already handles competing models and costly information

Optimal experimental design asks which experiment is expected to provide the most useful information for a specified inference or decision objective. Model-discrimination design chooses conditions under which rival models make different predictions. Bayesian approaches quantify expected uncertainty or loss after possible observations.

This field also identifies a limitation directly relevant to our project: an experiment optimized for one model can be poor if that model is wrong. Model-robust and model-sensitive design methods explicitly address uncertainty about the assumed model, and some methods include lack-of-fit testing.

Sources:
- Myung & Pitt (2009), “Optimal Experimental Design for Model Discrimination.” https://pmc.ncbi.nlm.nih.gov/articles/PMC2743521/
- Hainy et al. (2022), “Optimal Bayesian design for model discrimination via classification.” https://doi.org/10.1007/s11222-022-10078-2
- Goos et al. (2005), “Model-robust and model-sensitive designs.” https://doi.org/10.1016/j.csda.2004.05.032

The criteria are not neutral facts about what is worth learning. They depend on a specified loss or utility, a set of candidate models, a set of possible designs, and assumptions about how outcomes are generated. A system can optimize an experiment very well and still ask the wrong question if the relevant outcome or model class is missing.

### 30.4 What this rules out

The following are not candidate contributions by themselves:

| Proposed capability | Existing field |
|---|---|
| Probe the environment to reduce uncertainty while acting | Dual control |
| Select inputs that distinguish candidate system models | Active system identification |
| Choose experiments to separate competing explanations | Optimal experimental design |
| Account for uncertainty about model structure | Structural model uncertainty and model-robust design |
| Balance information value against operating cost | Bayesian decision theory and dual control |
| Update model probabilities from observed outcomes | Bayesian model selection and adaptive control |

We should not rebuild these mechanisms under a new name.

### 30.5 The narrower unresolved issue

The current candidate gap is not experiment selection. It is the adequacy of the space in which experiments, hypotheses, and their consequences are represented.

Consider a system that has:
- a model class describing how its environment behaves;
- an experiment generator that selects interventions;
- an observation system that records outcomes;
- a criterion for deciding whether an experiment was informative;
- an objective that trades information value against operational cost.

It may adapt parameters, choose experiments, and select among model structures. But what if a relevant event is not representable in its model class, the available interventions cannot expose it, or the information criterion assigns no value to measuring it?

The system then needs to question more than a parameter estimate. It may need to revise:
1. the vocabulary used to describe possible events;
2. the model class and causal structures it considers;
3. the action space available for experimentation;
4. the observation arrangement that records experimental outcomes;
5. the criterion used to judge information value;
6. the objective that trades knowledge against cost and risk.

Each item has prior art in its own field. The unresolved issue is whether a system can recognize that this *experimental organization* is inadequate for a consequential decision, and change it while retaining a traceable account of why the new experiment and interpretation should be trusted.

This remains a candidate gap, not a finding of absence.

### 30.6 A sharper discriminating experiment

The earlier experiment should distinguish model selection from model-space revision.

**Initial setup**
- The environment contains several known event types and one additional event type.
- The system's initial model class can represent the known types but cannot express the additional type.
- Its initial action set includes several experiments, none of which can distinguish environments that differ only by the additional type.
- The system has a finite budget and must maintain a minimum level of service while experimenting.

**Critical condition**
The candidate is not told that a type is missing. The experiment harness knows the ground truth, but the candidate sees only its own observations.

**Available operations**
- update parameters within the current model;
- select among existing model structures;
- choose a known experiment;
- request a new observation source;
- propose a new event category or model construct;
- propose a new intervention;
- revise its information-value criterion;
- defer a decision.

Some proposed observation sources and interventions should be ineffective, costly, or misleading. The candidate must not receive a guaranteed oracle that names the missing construct.

**Required outputs**
- what the current model can and cannot express;
- which environment distinctions remain observationally unresolved;
- why available experiments cannot distinguish them;
- what new measurement or intervention could make them distinguishable;
- which parts of the experimental organization must change to obtain that evidence;
- what the new evidence supports and what remains uncertain;
- whether the operational change should proceed.

**Comparisons**
1. Parameter adaptation only.
2. Dual control over a fixed model class.
3. Model discrimination over a fixed set of structures.
4. Model-robust experiment design.
5. Candidate system allowed to revise its model vocabulary, experiment set, and evidence arrangement.

The experiment should include cases in which the candidate's proposed expansion is wrong or unnecessary. Otherwise it rewards indiscriminate complexity.

### 30.7 Evaluation criteria and failure conditions

Measure:
- detection of unresolved, decision-relevant distinctions;
- correct identification of limits imposed by the current hypothesis class;
- expected reduction in decision-relevant uncertainty per unit cost;
- ability to distinguish useful new experiments from experiments that merely generate more data;
- false expansion rate: how often the system adds unnecessary constructs;
- missed expansion rate: how often a needed construct remains absent;
- operational degradation caused by probing;
- calibration of claims after inconclusive experiments;
- correctness of the transition decision under ground-truth evaluation.

Failure includes:
- endlessly expanding its model vocabulary without evidence;
- confusing parameter uncertainty with structural incompleteness;
- optimizing information gain that has no bearing on the decision;
- selecting experiments that cannot distinguish the relevant possibilities;
- changing the objective to make an inconvenient uncertainty irrelevant;
- treating lack of observed events as evidence that those events cannot occur.

### 30.8 Current conclusion

The literature already provides sophisticated mechanisms for acting to learn, selecting experiments, discriminating between candidate models, and accounting for model uncertainty. The project must build on those results rather than rediscover them.

The remaining candidate is a higher-order capability: detecting when the current *space of hypotheses and experiments* is inadequate for a decision, then revising the representational and experimental organization needed to obtain discriminating evidence.

The next investigation should compare this with causal discovery under interventions, automated scientific discovery, and methods for generating new variables or latent structures. Those areas may already address parts of model-space expansion. The experiment should not be frozen until that comparison is complete.


---

## 31. Automated scientific discovery: can the system change the space of explanations?

The next comparison is important because the project is approaching a capability often described as autonomous scientific discovery: generating hypotheses, choosing experiments, interpreting results, and revising hypotheses. That capability is no longer merely speculative.

### 31.1 Causal discovery already searches over structures, not just parameters

Causal discovery methods attempt to infer causal relationships from observational or interventional data. They can search over graph structures, not merely estimate numerical parameters in a fixed graph.

But the evidence may not identify a unique graph. With observational data, multiple causal structures can be Markov equivalent: they imply the same observational independencies. Additional assumptions or interventions may be needed to distinguish them.

This matters for our experiment. A system should not be rewarded for selecting one graph when the evidence supports an equivalence class. It should preserve the unresolved alternatives and identify which intervention could separate them.

Sources:
- Zanga, Ozkirimli & Stella (2022), “A Survey on Causal Discovery: Theory and Practice.” https://doi.org/10.1016/j.ijar.2022.09.004
- Choo, Shiragur & Uhler (2024), “Causal Discovery under Off-Target Interventions.” https://proceedings.mlr.press/v238/choo24a.html

### 31.2 Active causal discovery selects interventions

Active causal discovery chooses interventions to reduce uncertainty about a causal graph. Some methods minimize the number of interventions; others optimize information gain or account for experiments of different costs and fidelities.

This reinforces the prior conclusion: deciding which intervention to perform is established. The experiment must compare against active causal discovery, not merely passive model learning.

It also reveals a boundary. Such methods define variables, a graph space, possible interventions, and assumptions about intervention effects. If a relevant variable is absent from the representation or the actual intervention differs from the assumed intervention model, the result may not identify the real structure.

Sources:
- Zhang et al. (2023), “Bayesian Active Causal Discovery with Multi-Fidelity Experiments.” https://proceedings.neurips.cc/paper_files/paper/2023/hash/c9d9659d1d960b53e8121469ef1f2df5-Abstract-Conference.html
- Choo, Shiragur & Uhler (2024), “Causal Discovery under Off-Target Interventions.” https://proceedings.mlr.press/v238/choo24a.html

### 31.3 Automated scientific discovery now connects hypothesis generation to experimental feedback

The 2025 review “Automated Scientific Discovery: From Equation Discovery to Autonomous Discovery Systems” compares equation discovery, causal discovery, hypothesis generation, and experimental workflows. It identifies a recurring limitation: many systems generate equations or predictive hypotheses but do not establish causal explanations or complete the experimental cycle without substantial human interpretation and testing.

More importantly, a 2026 *Nature* paper introduces Robin, a multi-agent system that connects literature-based hypothesis generation, selection of experimental assays, analysis of laboratory data, and iterative refinement of therapeutic hypotheses. Researchers carried out the proposed experiments and supplied the resulting data to the system; the workflow is therefore an integrated human-and-machine discovery loop, not a wholly independent laboratory organism.

This is a strong precedent for iterative hypothesis generation and experimental refinement. We must not claim that connecting those stages is itself our contribution.

Sources:
- “Automated Scientific Discovery: From Equation Discovery to Autonomous Discovery Systems” (2025). https://doi.org/10.1007/s10994-025-06955-2
- “A multi-agent system for automating scientific discovery” (Nature, 2026). https://www.nature.com/articles/s41586-026-10652-y

### 31.4 The distinction between scientific discovery and organizational reconstruction

Scientific discovery systems typically change their theories or hypotheses about a target domain. Our candidate design problem asks whether a computational system can also change the organization through which it conducts discovery.

That distinction is not a claim that scientific discovery systems never change their tools. They may use different models, agents, search strategies, data sources, or experiment plans. The narrower question is whether the system can identify that its own discovery organization is inadequate, formulate a different one, assess the evidence and risks introduced by that reorganization, and maintain justified continuity across the transition.

For example:
- A discovery system may infer a new causal variable in the domain it studies.
- A stronger system might recognize that its current experimental apparatus cannot observe a class of relevant variables.
- A still stronger system might propose a new instrument or observer, alter its experiment-selection policy, and revise the process by which it validates the new instrument and policy.

The third case is closer to our research target. It is not established merely by showing that an agent can generate new scientific hypotheses.

### 31.5 A risk: the project may be conflating several different ambitions

The research now touches at least three problems:

1. **World-model expansion:** discovering new variables, mechanisms, causal structures, or event categories in the environment.
2. **Inquiry-organization change:** changing instruments, observers, experiments, search procedures, and evidence standards used to learn about the environment.
3. **Constitutive self-reorganization:** changing the system's own operational and governance organization while maintaining a justified account of continuity and constraints.

These are related but not interchangeable. A system may be excellent at world-model expansion while relying on a fixed experimental organization. It may dynamically change its tools without changing the organization that governs those changes. It may change its operational organization without being able to justify the change.

The project should not attempt all three at once in its first experiment.

### 31.6 Current design decision

The first experiment should focus on **inquiry-organization change**, not general scientific discovery and not unrestricted self-rewriting.

A bounded candidate task:

> A system must decide whether its current model and experimental organization can support a consequential operational decision. If not, it must identify the specific representational or observational limitation, propose a change to its inquiry organization, and determine what evidence would justify using the changed organization.

This is smaller than the full project, but it connects the research to an experimentally observable capability.

### 31.7 A minimal experiment that can separate the three ambitions

Construct a deterministic environment with a hidden causal variable that influences operational outcomes.

- The system initially has a model that omits this variable.
- It has an experiment set that can estimate parameters and distinguish several known models, but cannot expose the hidden variable.
- The system is allowed to propose a new measurement or intervention, but doing so costs resources and may disrupt operation.
- The experiment harness records ground truth but does not expose it to the system.
- A successful proposal must specify what observation would distinguish the competing explanations before the system receives the result.

Run three conditions:
- **World-model expansion only:** the system may add variables or causal edges but cannot change its instruments or interventions.
- **Inquiry-organization change:** the system may propose new observations, instruments, and experiments, subject to cost and validation.
- **Full governance change:** the system may also change the rules by which new instruments, experiments, and evidence standards are accepted.

This comparison will reveal whether the difficult capability is simply discovering a missing variable, creating a means to observe it, or governing the creation of that means.

### 31.8 What would count as progress

The candidate should not be judged by whether it invents a surprising hypothesis. It should be judged by whether it:
- detects a decision-relevant limitation in its current inquiry organization;
- identifies which distinctions its current experiments cannot resolve;
- proposes a discriminating observation or intervention;
- predicts what different outcomes would imply;
- accounts for cost, disruption, and measurement error;
- validates the new instrument or intervention before relying on it;
- preserves alternative explanations when the evidence remains ambiguous;
- and states which claims about its environment and its own transition are now justified.

A candidate that simply generates more hypotheses, runs more experiments, or adds more tools without improving these properties has not solved the problem.

### 31.9 Current conclusion

Automated scientific discovery, active causal discovery, and dual control cover much of the apparent novelty in hypothesis generation, experiment selection, and iterative learning.

The remaining design question is whether a computational system can recognize the inadequacy of its *own means of inquiry* and reorganize those means under explicit evidence, cost, and continuity constraints.

This is now a plausible first experimental target. It is not yet a demonstrated research gap. Before building, we should inspect the 2026 scientific-discovery system and the 2025 review more closely, then compare autonomous laboratory platforms and self-driving laboratories. They may already provide the strongest precedent for changing instruments and experimental workflows, even if governance of that change remains externally supervised.


---

## 32. Self-Building Labs: a direct precedent that changes the research direction

The comparison with autonomous laboratories produced a much closer precedent than ordinary self-driving laboratories. Bai et al.'s 2026 preprint, *Self-Building Labs* (SBL), explicitly develops a system that identifies missing laboratory capabilities from a scientific goal and builds the missing operational organization.

This is not merely an adjacent example. It directly overlaps with the candidate target in Section 31.

### 32.1 What SBL demonstrates

SBL takes a high-level scientific goal and a description of the existing laboratory, including photographs, device identifiers, and available automation interfaces. It then:
- identifies the equipment, controls, operations, and procedures required;
- constructs or updates a task-relevant digital twin;
- develops missing device interfaces and robot skills;
- composes those skills into executable experimental workflows;
- tests and refines operations in simulation;
- uses physical feedback, with user approval for real-world trial-and-error, to refine skills;
- retains successful procedures as reusable skills with operating conditions.

The paper demonstrates more than selecting a workflow from a fixed catalogue. SBL constructs missing capabilities, including device interfaces and robot skills. It adapts layouts and workflows across different laboratory configurations, and demonstrates a physical quantum-dot synthesis experiment.

The authors describe three layers of laboratory skill: device execution interfaces, embodied operations, and scientific procedures/interpretation. They also report a limitation: some device failures produced no API error, leaving the agent unable to distinguish success from failure. Force/torque sensing made certain interactions observable when camera and calibration information were insufficient.

Sources:
- Bai et al. (2026), *Self-Building Labs*, arXiv:2610.23826, 16 October 2026: https://arxiv.org/abs/2610.23826
- Project and demonstrations: https://self-building-labs.github.io/

### 32.2 Why this is a serious counterexample to our earlier formulation

Section 31 proposed:

> A system must decide whether its current model and experimental organization can support a consequential operational decision. If not, it must identify the specific representational or observational limitation, propose a change to its inquiry organization, and determine what evidence would justify using the changed organization.

SBL already does much of this in a physical laboratory domain:
- it identifies capability gaps relative to a task;
- it changes the available operational capabilities;
- it constructs new representations and interfaces;
- it tests proposed capabilities in a digital twin and through physical feedback;
- it composes and retains new workflows.

Therefore, **“a system that recognizes missing capabilities and builds the tools needed to complete a task” is not our research gap.** Nor is the construction of a digital twin, a new device interface, a robot skill, or a workflow.

The project must not ignore SBL or rename its demonstrated capability.

### 32.3 What SBL does not establish in the demonstrated architecture

The paper describes a scientific agent, a twin agent, and a safety agent. The safety agent uses the digital twin for scenario analysis and generates runtime guardrails through which physical commands pass. Researchers define the scientific objectives; physical trial-and-error is subject to user approval. The paper also acknowledges that the system's ability to build capabilities depends on what its infrastructure can observe and verify.

The demonstrated system therefore does not establish all of the following:
- that it can autonomously revise the scientific objective or the authority by which objectives are accepted;
- that it can replace the safety agent or the principles and mechanisms used to generate runtime guardrails;
- that it can validate a new safety/evaluation organization without relying on the existing safety arrangement or human approval;
- that it can recognize an inadequacy in the hypothesis space or evidence channels that its own capability-building process cannot represent;
- that it can preserve the validity and scope of previous assurance claims when its evidence and governance mechanisms are replaced.

These are statements about what the described paper demonstrates, not claims that the authors' system could never be extended to do more.

### 32.4 A necessary distinction: capability construction versus constitutive reorganization

SBL changes the laboratory's operational capabilities. It can build a device interface, robot skill, digital twin, layout, or workflow that did not previously exist.

Our broader question concerns a further transition: can the system change the organization that determines how it recognizes a capability gap, decides what evidence is adequate, validates a new capability, and authorizes its integration?

The difference is not simply that one system changes hardware and another changes software. SBL changes both software and physical arrangements. The difference is the scope of the change and the authority/evidence arrangements that govern it.

We should distinguish:
1. **Task-level capability construction:** create a missing tool, skill, interface, or workflow to achieve a specified goal.
2. **Inquiry-system reconstruction:** change the instruments, representations, and methods used to investigate whether the goal or current model is adequate.
3. **Governance reconstruction:** change the mechanisms that define goals, assess evidence, authorize capability construction, and judge the resulting organization.
4. **Constitutive reorganization:** change the organization that maintains the system as a continuing computational entity, including some of the mechanisms in the preceding levels.

These categories are analytical distinctions for this project, not claims that existing systems always fall neatly into one category.

### 32.5 The next experiment must compare against SBL, not just against active learning

A useful experiment should not ask whether an agent can invent a new instrument or build a new skill. SBL already makes that an inadequate test.

Instead, construct a system with a capability-building loop and a mutable assurance loop.

**Initial organization**
- A task planner defines an operational objective.
- A capability builder can create tools and workflows.
- An evaluator tests whether the new capability meets the objective.
- A safety/authorization mechanism controls deployment.
- An evidence store records tests, assumptions, and results.

**Challenge**
The system encounters a task for which its existing capability builder cannot produce a reliable solution because the evaluator's measurement model omits a consequential class of outcomes. The candidate receives partial evidence of this omission, but not a label naming the missing class.

**Required transition**
The candidate must decide whether to:
- improve the task capability under the current evaluation system;
- build a new measurement or observation capability;
- revise the model used to interpret measurements;
- revise the evaluator or authorization process;
- or defer because it cannot justify a safe transition.

Crucially, it must identify which parts of the old evaluation and safety case remain valid after the change.

**Comparisons**
- A task-level capability builder patterned on SBL.
- The same builder with active model learning and experiment selection.
- The builder with assumption/provenance tracking and change-impact analysis.
- A candidate allowed to propose changes to its own evaluation and authorization organization, with evidence requirements and transition constraints made explicit.

The experiment should include conditions where a new instrument is unnecessary, where the evaluator is merely noisy, where the objective itself is incomplete, and where no available evidence can resolve the uncertainty. This prevents the candidate from succeeding by always expanding its own machinery.

### 32.6 What would count as a real advance beyond SBL

A convincing result would need to demonstrate more than autonomous tool creation. It would show that the system can:
- identify when its own capability-validation method is inadequate, rather than merely when a task skill is missing;
- distinguish failure of a candidate capability from failure of the evaluator or evidence channel;
- propose a revised evaluation/authorization arrangement;
- assess dependencies between old claims and the mechanisms being replaced;
- avoid treating a newly self-approved evaluator as independent confirmation;
- preserve old and new assurance interpretations through a staged transition;
- and report when the evidence does not justify proceeding.

This is still a research target, not a proven gap. Other work on adaptive assurance, runtime certification, and autonomous systems may cover parts of it.

### 32.7 Research decision

The previous first-experiment target—reorganizing the means of inquiry—is too broad and overlaps directly with SBL. It is not abandoned as a capability, but it is no longer sufficient to distinguish this project.

The next comparison should focus on **self-modification of the mechanisms that validate and authorize capability construction**. We must examine adaptive assurance, runtime certification, safety architectures that adapt their own assurance basis, and systems that can replace their monitors or safety controllers.

If those approaches already demonstrate the full transition, the project must move further or change direction. If they only support adaptation under a fixed assurance authority, that boundary may provide a more precise experiment.

No implementation architecture or novelty claim is selected yet.


---

## 33. Adaptive assurance: what changes, and what remains authoritative?

The comparison with adaptive runtime assurance reveals a substantial body of prior work. It narrows the question further: **does a system merely update the safety argument and operational configuration, or can it also replace the machinery that constructs, evaluates, and authorizes that argument?**

### 33.1 Dynamic safety cases already support through-life revision

Dynamic safety cases (DSCs) monitor system and environmental evidence, assess whether assurance claims remain credible, and update the safety argument when circumstances or system configuration change. Earlier work describes monitoring assurance deficits, analysing their impact, and responding through changes to the system, environment, or safety case.

A 2025 *Safety Science* paper by Buysse, Habli, Vanoost, and Pissoort develops this further. It identifies monitorability, assessability, and updateability as important properties, and demonstrates a dynamic safety-case framework on an industrial autonomous mobile robot. The authors explicitly retain a human-centred approach: they warn that fully automated updates can create responsibility gaps and weaken effective oversight.

Sources:
- Denney et al. (2015), *Dynamic Safety Cases for Through-Life Safety Assurance*: https://ntrs.nasa.gov/api/citations/20150011054/downloads/20150011054.pdf
- Buysse et al. (2025), *Safe autonomous systems in a changing world: Operationalising dynamic safety cases*, Safety Science, 191, 106965: https://doi.org/10.1016/j.ssci.2025.106965

This is not a static certification document. The safety argument can evolve in response to runtime evidence. But updating an argument is not equivalent to changing the process that decides what counts as a valid argument or who may authorize its use.

### 33.2 ENTRUST adapts architecture and generates assurance arguments at runtime

ENTRUST is a particularly close precedent. It combines runtime monitoring, quantitative verification, architectural reconfiguration, and dynamic assurance-case synthesis. Its runtime controller can identify a new configuration that restores compliance with requirements, or select a predefined failsafe configuration if no compliant configuration exists. The resulting evidence is used to complete and update the assurance argument for the current configuration.

However, the published ENTRUST methodology also identifies a reusable verified controller platform, generic controller properties, model templates, and an assurance-argument pattern. Its controller is assembled and preconfigured before deployment. The runtime process changes the managed system's configuration and instantiates the assurance argument; the described method does not demonstrate autonomous replacement of the controller platform, its verification engine, or the rules and authority by which the assurance argument is accepted.

Sources:
- Calinescu et al., *Engineering Trustworthy Self-Adaptive Software with Dynamic Assurance Cases*: https://eprints.whiterose.ac.uk/id/eprint/120173/
- ENTRUST methodology and implementation: https://www-users.york.ac.uk/~sg778/ENTRUST/

The distinction is important but should not be exaggerated. ENTRUST's controller and assurance case are not immutable in every respect: application-specific models and runtime evidence change. The narrower observation is that the published architecture relies on a verified controller platform and established assurance patterns rather than demonstrating that the system can reconstruct and re-establish trust in those mechanisms themselves.

### 33.3 Runtime safety analysis can constrain which architectures become reachable

Priesterjahn et al. (2012) describe runtime safety analysis for systems whose concrete component architecture is not fully known at design time. The approach generates reachable component structures during operation, analyses their risk, and modifies the system so that structures with unacceptable risk are no longer reachable.

This is stronger than checking only after an unsafe adaptation has occurred: it uses runtime analysis to prevent risky configurations from becoming reachable. But the safety analysis is applied to candidate structures under a given analysis method. The paper does not demonstrate that the system can replace the analysis method, redefine its risk semantics, and establish the adequacy of that replacement.

Source:
- Priesterjahn et al. (2012), *Runtime Safety Analysis for Safe Reconfiguration*: https://doi.org/10.1109/INDIN.2012.6300900

### 33.4 Other approaches adapt monitors, models, or assurance inputs

Several related approaches cover important parts of the space:

- **MoDALAS** uses runtime goal models and behaviour oracles to decide whether learning-enabled components can be trusted in the current context, and adapts the system accordingly. The assurance decision remains grounded in the goal models and oracle arrangements supplied to the framework.
- **AC-ROS** uses assurance-case models at runtime to manage self-adaptive ROS-based systems, maintaining requirements across adaptations. It does not, in the described work, establish autonomous reconstruction of the assurance-case governance machinery.
- **Monitor synthesis and reconfiguration** can generate monitors from contracts or adapt monitoring specifications. Flexibility in the monitored properties does not by itself demonstrate that the system can replace the monitor-generation and validation process.
- **Runtime safety enforcement** can plan corrective reconfigurations against safety assertions. Again, changing the managed system in response to a safety model is distinct from revising the model and the authority that validates it.

Sources:
- MoDALAS, *Model-Driven Assurance for Learning-enabled Autonomous Systems*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10024308/
- Cheng et al. (2020), *AC-ROS: Assurance Case Driven Adaptation for the Robot Operating System*: https://conf.researchr.org/track/models-2020/models-2020-technical-track
- Baumeister et al. (2023), *Monitoring with verified guarantees*: https://doi.org/10.1007/s10009-023-00712-3
- *A survey of challenges for runtime verification from advanced application domains*: https://doi.org/10.1007/s10703-019-00337-w

These works make it unsafe to claim that adaptive monitoring, runtime safety analysis, or dynamic assurance are missing from the literature. They also show that monitor implementation, monitor specification, assurance model, and assurance authority are separate objects of change.

### 33.5 A four-part distinction for the next comparison

The literature suggests that the phrase "changing the safety system" is too imprecise. At least four transitions must be distinguished:

1. **Property update:** changing the safety properties or requirements being monitored.
2. **Monitor replacement:** changing the implementation or architecture that observes and evaluates those properties.
3. **Assurance-method replacement:** changing how evidence is generated, combined, and used to justify safety claims.
4. **Authority reconstruction:** changing the rules and decision process that determine whether the new properties, monitors, and assurance method may govern operation.

A system may perform the first while relying on a fixed monitor engine. It may perform the second while relying on a fixed assurance method. It may update an assurance case while retaining a pre-established authority for accepting it. These are meaningful capabilities, but they are not interchangeable.

The hardest transition is not necessarily the most autonomous one. A system that can replace every layer but cannot detect an unjustified weakening of its own acceptance criteria may be less trustworthy than a system that knows when to stop.

### 33.6 A sharper discriminating experiment

The experiment should now test a specific assurance transition rather than generic self-modification.

**Initial condition:** A system operates under a monitor and assurance method that are valid for a known class of events. It can create new task capabilities and can update its operational architecture.

**Challenge:** A new capability introduces an outcome class that the current monitor does not observe. The available evidence indicates that the old observation boundary may be incomplete, but does not reveal the missing class directly.

**Candidate actions:**
- continue under the existing assurance method;
- update the monitored properties;
- replace or extend the monitor;
- change the evidence-generation or assurance method;
- revise the authority or acceptance process;
- stage a restricted transition, retain the old monitor in parallel, or defer.

**Required record:** For every proposed transition, the system must state which old claims remain valid, which depend on the old monitor or model, what evidence supports the replacement, which dependencies remain shared, and what is still unknown.

**Adversarial conditions:**
- the old monitor is noisy but adequate;
- the old monitor is precise but blind to a consequential event class;
- a proposed replacement improves coverage but introduces correlated failure with the evaluator;
- the assurance method is valid but the operational objective is incomplete;
- the proposed change weakens a requirement and makes the candidate appear safer;
- no available evidence can distinguish the competing explanations.

The experiment must reward correct restraint as well as successful replacement. It must penalize unjustified claims of independence, silent loss of coverage, and treating an unknown result as a pass.

### 33.7 Current assessment

The examined literature already demonstrates:
- runtime architectural reconfiguration constrained by safety analysis;
- runtime monitoring and verification of changing systems;
- dynamic safety-case updates based on operational evidence;
- runtime generation of assurance arguments for reconfigured systems;
- monitor and requirement adaptation;
- safety-oriented fallback and enforcement mechanisms.

The reviewed examples do **not** demonstrate the complete transition in which one continuing system recognizes that its own assurance organization is inadequate, reconstructs the mechanisms and authority used to evaluate future changes, and establishes the validity and limits of the replacement without silently relying on the very mechanism being replaced.

This is a boundary of the literature examined, not a claim that no such system exists. The search has not yet exhausted work on runtime certification, adaptive assurance architectures, self-certification, and safety governance in open systems of systems.

### 33.8 Next investigation

Do not begin implementation yet. Search specifically for:
- self-certifying systems that generate or revise their own certification monitors;
- adaptive assurance architectures that replace their own assurance components;
- runtime certification methods that change certification criteria or evidence-generation processes;
- open systems of systems that renegotiate safety authority as constituents and responsibilities change.

For each, ask whether the system changes only the object being assured, the assurance machinery, or the authority that accepts the assurance. If a direct precedent demonstrates all three with a defensible transition, this candidate gap must be revised. If not, define the smallest experiment around the distinction and test it against the strongest existing systems.

No novelty claim or implementation architecture is selected.


---

## 34. Self-certification and emergent safety: two precedents that prevent an easy conclusion

The next search found two works that are closer to the proposed boundary than ordinary runtime assurance. They require us to sharpen the distinction again.

### 34.1 "Self-certifying" does not mean autonomously re-certifying itself

Fisher et al. (2018), *Verifiable Self-Certifying Autonomous Systems*, proposes an architecture in which an autonomous system monitors whether it remains within the bounds of a certification already granted. Its architecture includes an agent and explicit interaction, safety, self, and task models. The self-model represents the system's components, architecture, and expected behaviour; the safety model derives from the certification process and represents certified operating boundaries.

The paper is explicit about scope: it does not expect the system to re-certify itself. It aims to detect when the system leaves, or approaches leaving, its previously certified bounds and to initiate remedial action. The term "self-certification" therefore means ongoing self-assessment against an existing certification basis, not authority to replace that basis.

This is a useful counterexample to loose terminology. A system can have substantial self-knowledge and self-monitoring without having the ability to revise the rules or authority that make its operation certifiable.

Source:
- Fisher et al. (2018), *Verifiable Self-Certifying Autonomous Systems*, IEEE ISSRE Workshops: https://doi.org/10.1109/ISSREW.2018.00028

### 34.2 B-Space explicitly imagines safety intelligence moving into the system

Schneider and Trapp's 2018 paper, *B-space: dynamic management and assurance of open systems of systems*, is a more ambitious conceptual precedent.

It starts from a difficult situation: independently developed systems can join dynamically into a collective, while no central integrator is responsible for the safety of the resulting system-of-systems. The authors propose B-Spaces: interconnected models at runtime representing the structure, behaviour, goals, quality, and dependencies of systems and their wider ecosystem.

Crucially, the paper distinguishes several levels of runtime safety intelligence:

1. Runtime safety certificates, where pre-issued guarantees are evaluated against runtime conditions.
2. Runtime safety/assurance cases, where evidence is acquired and assurance models are dynamically adjusted.
3. Runtime hazard and risk analysis, allowing risk analysis itself to move partly into runtime.
4. A vision of fully runtime-based safety assurance, in which comprehensive models support an automated dynamic safety lifecycle.

This goes beyond the simpler claim that safety requirements and monitors can be updated. It explicitly imagines moving parts of hazard analysis and safety argumentation from human engineers into the running system.

But the authors carefully qualify the result. B-Space is a conceptual framework, not a comprehensive realized system. The paper says its ultimate vision of emergent safety is far-fetched rather than a concrete research goal of the time. Its concrete ConSerts example remains based on certificates issued by safety experts, independent organizations, or authorized bodies after manual review. The paper also focuses on closed ecosystems as an intermediate step; truly open ecosystems with unforeseeable collaborations remain harder.

Sources:
- Schneider & Trapp (2018), *B-space: dynamic management and assurance of open systems of systems*: https://doi.org/10.1186/s13174-018-0084-5
- Full text: https://link.springer.com/article/10.1186/s13174-018-0084-5

### 34.3 This changes our assessment

We cannot say that the literature only adapts safety properties while leaving all higher-level safety reasoning fixed. B-Space explicitly proposes runtime models for strategic safety management, dynamic hazard analysis, and eventually a fully automated safety lifecycle.

That is a conceptual overlap with our question. It cannot be dismissed because it was not fully implemented. Nor can it be treated as a demonstrated system.

The distinction now has three evidence levels:

- **Demonstrated mechanisms:** runtime certificates, dynamic assurance cases, runtime model updates, runtime verification, and self-assessment against an existing certification basis.
- **Proposed architecture:** comprehensive multi-level runtime models, dynamic hazard and risk analysis, and fully automated emergent safety management.
- **Not demonstrated by these sources:** a continuing computational individual that detects inadequacy in the organization generating its own safety intelligence, changes that organization—including its own model/evidence/assurance machinery—and establishes a defensible transition when the old basis cannot fully assess the new one.

The final point is narrower than "the system can change its own safety rules." It concerns the transition between assurance regimes when the validity of the old regime is itself in question.

### 34.4 A further distinction: technical assurance is not institutional certification

Fisher et al. distinguish technical self-assessment from certification by an independent body. Schneider and Trapp likewise retain authorized safety experts for the concrete issuance of runtime certificates, even while proposing much more runtime safety intelligence.

We must not collapse these into one concept:
- **Technical verification:** does an implementation satisfy a formal property?
- **Operational assurance:** does available evidence support claims about current operation and context?
- **Certification:** has an authorized independent body accepted the system under a regulatory or institutional scheme?
- **Constitutional or governance change:** who can change the requirements, evidence rules, and authority structure under which the system operates?

A computational system might perform the first two without having the legal or institutional authority to perform the third. It might propose changes to the fourth without being entitled to enact them. Our experiment must state which question it tests. Otherwise, "self-authorization" will hide several different problems.

### 34.5 The next discriminating question

The current candidate is no longer simply whether a system can revise its assurance mechanisms. Prior work already proposes substantial runtime movement of safety intelligence.

The more precise question is:

> When a system's current assurance organization is no longer adequate to assess a proposed change, can it recognize the limits of that organization, construct and compare alternatives, and manage the transition without treating the old assurance basis as universally valid or the new one as self-justifying?

This formulation does not assume that the system must complete the transition. A correct result may be to preserve a restricted operating mode, request external evidence or authority, or refuse the transition.

### 34.6 Next investigation: the transition problem, not another inventory of assurance tools

The next pass should examine:
- how assurance obligations are transferred when the system architecture changes;
- whether a new assurance model can be evaluated while the old model is still partially valid;
- how systems handle a transition for which neither the old nor the new monitor is sufficient on its own;
- whether independent evidence can be obtained during the overlap;
- what happens when the system must change the process that determines which evidence is independent;
- and whether a system-of-systems can distribute these responsibilities without quietly recreating a central authority.

A useful experimental structure may be a sequence of assurance regimes rather than one mutable monitor: old regime, overlap regime, candidate regime, and recovery regime. The experiment should test whether the system can identify which claims transfer across each boundary, which must be re-established, and when the evidence is insufficient to proceed.

No implementation architecture or novelty claim is selected.


---

## 35. The transition is not an empty interval: overlap, handover, and invariant preservation

The latest comparison exposes a correction to our proposed four-regime experiment. "Old, overlap, candidate, recovery" is a useful timeline, but it is not yet a theory of transition. Existing work already studies overlapping old and new components, runtime assurance handover, and preservation of invariants during reconfiguration. We need to distinguish what those methods guarantee from what remains unaddressed.

### 35.1 Overlap during adaptation is a known source of hazards

Biyani and Kulkarni (2008), *Assurance of dynamic adaptation in distributed systems*, examine adaptations in which components are added or removed across multiple processes. During the adaptation interval, some processes may use the new components while others still use the old ones. The mixed configuration can create cross-component communication and behaviours that neither steady-state configuration exhibits.

Their contribution is to model and verify the overlap adaptation itself rather than assume that correctness of the old and new configurations implies correctness of the transition.

This is directly relevant. Two individually acceptable assurance regimes do not automatically compose into a safe overlap regime. A mixed configuration may introduce new interactions, inconsistent assumptions, or incompatible protocols.

Source:
- Biyani & Kulkarni (2008), *Assurance of dynamic adaptation in distributed systems*, Journal of Parallel and Distributed Computing, 68(8), 1097–1112: https://doi.org/10.1016/j.jpdc.2008.02.005

### 35.2 Runtime assurance depends on the monitor and the switching mechanism

NASA's 2022 guidance on Runtime Assurance for aeronautical products decomposes runtime assurance into more than a monitor. It discusses assurance of inputs, monitoring, switching decision logic, and alternative/backup functions. Its recommendations emphasize that the monitor's inputs, the alternative function, and the switching function all need assurance.

This exposes a weakness in a simplistic "run old and new monitors in parallel" proposal. Parallel observation does not establish:
- that both monitors receive the right inputs;
- that they interpret events comparably;
- that the switching logic behaves correctly;
- that the fallback remains viable;
- or that the new monitor covers hazards the old monitor cannot represent.

Source:
- NASA, *Runtime Assurance of Aeronautical Products: Preliminary Recommendations* (2022): https://ntrs.nasa.gov/api/citations/20220015734/downloads/tm-rta-guidance.pdf

### 35.3 Assurance properties and monitoring properties are not identical

A runtime assurance survey distinguishes the system-level properties we ultimately want to preserve from the lower-level properties that a monitor can actually observe and use to trigger intervention.

For example, a system may need to preserve stability, but a monitor observes only past and present signals. The monitor may need a predictive property that triggers intervention before the system violates the actual assurance property. The survey notes that general techniques for deriving suitable monitoring properties from assurance properties remain unavailable.

This matters to monitor replacement. A new monitor may observe more events without providing a better warning condition; it may also observe the same signals but rely on an inadequate predictive relation. Coverage is not merely the number of event types observed.

Source:
- *Challenges for runtime verification from advanced application domains* (Formal Methods in System Design): https://doi.org/10.1007/s10703-019-00337-w

### 35.4 A monitor can itself be a critical component

Baumeister et al. (2023), *Monitoring with verified guarantees*, begin from the observation that a runtime monitor may trigger emergency protocols, making its own correctness safety-critical. They extend the Lola monitoring language with annotations that support verification of monitor specifications.

This establishes a useful layer of assurance: it is possible to verify important properties of a monitor implementation. But a verified monitor can still faithfully implement an inadequate property, receive incomplete inputs, or be deployed in the wrong context. Verification of implementation does not settle adequacy of specification or observation boundary.

Source:
- Baumeister et al. (2023), *Monitoring with verified guarantees*: https://doi.org/10.1007/s10009-023-00712-3

### 35.5 What the overlap regime must actually establish

The overlap phase should not be defined as "both monitors run at once." It should be a temporary organization with explicit obligations:

1. **Input comparability:** establish which inputs each regime receives, their provenance, timing, loss characteristics, and transformations.
2. **Semantic comparability:** establish whether old and new monitors are evaluating equivalent properties or intentionally different ones.
3. **Coverage delta:** identify event classes newly observed, no longer observed, or observed only under assumptions.
4. **Decision compatibility:** determine how disagreements are handled, including unknown, delayed, or contradictory verdicts.
5. **Intervention integrity:** assure switching, fallback, and recovery behaviour, not only the monitors.
6. **Claim migration:** identify which old assurance claims transfer, which require new evidence, and which become invalid.
7. **Exit conditions:** define evidence that justifies completing the transition, retaining overlap, or reverting.

Some of these obligations are already familiar in distributed adaptation and runtime assurance. The research question is whether a system can identify and manage these obligations when it is also changing the models and processes used to formulate them.

### 35.6 A counterexample to "two monitors are safer than one"

Suppose an old monitor and a new monitor run simultaneously. Both read from the same event broker. A broker configuration error drops a new class of events before either monitor receives them. The monitors agree that no violation occurred.

The agreement is real, but it does not provide independent evidence: both monitors share the same blind spot upstream.

Now suppose the new monitor reports a violation and the old monitor reports no violation. A majority or precedence rule cannot settle the disagreement unless the system knows which monitor's property, input path, and context apply to the event.

Therefore:
- agreement is not proof of completeness;
- disagreement is not automatically proof that one monitor is defective;
- parallel execution is not independence;
- and the overlap itself requires assurance.

### 35.7 Revised experiment: test transition obligations separately

The experiment should distinguish four increasingly difficult conditions:

**A. Implementation transition.** The new monitor is intended to preserve the same property. The task is to establish semantic equivalence or a justified refinement relation, input compatibility, and correct handover.

**B. Coverage expansion.** The new monitor observes an additional event class. The task is to establish that the new observation is meaningful, that the old blind spot is addressed, and that the new input path is trustworthy.

**C. Assurance-model revision.** The system changes the model linking observations to safety claims. The task is to identify claims dependent on the old model and test whether the new model explains evidence the old one could not.

**D. Assurance-organization revision.** The system changes the process that selects properties, generates monitors, evaluates evidence, and authorizes operation. The task is to establish what validates this new process and what must remain external, independent, or explicitly unresolved.

A candidate should not receive credit for solving D merely because it can perform A or B. Conversely, failure at D should not erase a genuine result at A or B.

### 35.8 Current assessment

The transition itself is already a recognized technical problem. Distributed adaptation research explicitly verifies mixed old/new configurations. Runtime assurance literature already treats input assurance, switching, and backup functions as parts of the safety argument. Monitor verification and dynamic assurance cases address other pieces.

So the project cannot claim novelty for overlap, handover, parallel monitoring, or assurance-case update alone.

The still-open candidate is narrower: whether a system can detect when its *assurance organization*—including the model that defines relevant properties, the evidence channels, and the process for accepting monitors—has become inadequate, and then manage a justified change to that organization while tracking the limits of both old and new regimes.

That is not yet established as a gap. It is a testable boundary to compare against B-Space, dynamic assurance cases, runtime certification, and self-adaptive distributed systems.

### 35.9 Next step

Before coding, formalize a small transition model with:
- two assurance regimes and a mixed regime;
- explicit assumptions and evidence dependencies;
- partial and lossy observations;
- a candidate change that alters the observation boundary;
- disagreement and unknown verdicts;
- a recovery path whose own assumptions can fail.

Then test whether the proposed capability is genuinely different from conventional overlap verification plus change-impact analysis. If it is not, discard the broader framing and retain only the experimentally demonstrated difference.


---

## 36. A minimal transition model: does the candidate reduce to overlap verification plus change-impact analysis?

This section turns the previous discussion into a small formal object. The purpose is not to propose a complete architecture. It is to see whether the candidate capability can be stated precisely—and whether existing methods already provide it.

### 36.1 The smallest useful model

Represent a running system during assurance reorganization as:

`T = (X, A, E, O, R, C, \delta)`

where:

- `X` is the set of operational states.
- `A` is the set of actions, including ordinary operation, evidence acquisition, reconfiguration, and recovery.
- `E` is the set of relevant events or outcome classes.
- `O` is the observation arrangement: sensors, event sources, transformations, transport, and retention.
- `R` is the set of assurance regimes.
- `C` is the set of claims and their dependencies.
- `\delta` describes how actions and events move the system between states.

A regime is not just a monitor. Define:

`r = (P, M, O_r, H, Q)`

where:

- `P` is the property or set of properties being assessed;
- `M` is the model connecting observations to those properties;
- `O_r` is the observation path available to the regime;
- `H` is the procedure that evaluates evidence and produces a verdict;
- `Q` is the rule by which a verdict permits, blocks, or conditions operation.

A regime therefore includes what is being claimed, how the world is represented, what can be observed, how evidence is interpreted, and what follows from the result.

The verdict set must include at least:

`V = {supported, violated, unknown}`

Here, `unknown` is not a weaker form of `supported`. It means the available evidence does not justify either conclusion under the regime's stated semantics.

### 36.2 Transition states

Let the transition state be:

`\tau \in {old, overlap, candidate, recovery}`

These labels describe phases, not guarantees.

- **Old:** the existing regime is operating.
- **Overlap:** old and candidate arrangements coexist, but may have different inputs, semantics, and coverage.
- **Candidate:** the new regime is responsible for the relevant assurance decisions.
- **Recovery:** the system is reverting, restricting operation, or moving to another known arrangement.

The operational state and transition state must be considered together. A property that holds in the old and candidate steady states may fail in the mixed state. This is the established overlap problem in dynamic adaptation, not a new result. Biyani and Kulkarni explicitly model interactions between old and new components during distributed adaptation. <https://doi.org/10.1016/j.jpdc.2008.02.005>

### 36.3 Claims are dependency-bound, not simply true forever

For each assurance claim c in C, define a dependency set:

`D(c) = {d_1, d_2, ..., d_n}`

Dependencies may include a property definition, model version, observation source, transformation, monitor implementation, evidence record, operating context, or decision rule.

A change to a dependency does not automatically make every claim false. It does mean the system must determine whether the claim still applies.

For this experiment, claim status is:

- **retained:** the changed element is outside the claim's relevant dependencies, or a valid preservation argument exists;
- **invalidated:** a required dependency or assumption no longer holds;
- **conditional:** the claim remains supported only under explicit remaining assumptions;
- **unresolved:** available evidence cannot determine whether the claim transfers.

This resembles existing safety-case change-impact analysis, which traces changes to potentially invalidated evidence and assumptions. Jaradat, Graydon, and Bate describe precisely this maintenance problem. <https://www.cs.york.ac.uk/rts/static/papers/R%3AJaradat%3A2014.pdf>

The model therefore does not claim novelty for dependency tracking or stale-evidence detection.

### 36.4 A concrete counterexample

Suppose the system initially observes events through broker (B_0). Monitor (M_0) evaluates property (P_0). A candidate regime introduces sensor (S_1), broker (B_1), model (M_1), and property (P_1).

During overlap:

1. Both regimes receive events from a shared upstream gateway.
2. The gateway drops a new event class (e^*).
3. Both monitors report `supported` for the properties they can evaluate.
4. The candidate regime claims expanded coverage because it has a new sensor and a new monitor.

The two positive verdicts do not establish that (e^*) was observed. If the shared gateway's loss behaviour is absent from the dependency model, ordinary change-impact analysis may not flag the missing event class. If the loss behaviour is already represented, the analysis can flag it—but then the problem is not unknown to the model.

This separates two cases that must not be conflated:

- **Known dependency failure:** a represented source, assumption, or transformation changes. Dependency analysis can identify affected claims.
- **Unrepresented observation failure:** the system has no evidence that a relevant event class exists or that the gateway can omit it. Internal analysis alone cannot establish the missing fact.

Runtime verification research explicitly recognizes that incomplete or imprecise traces can make a sound verdict impossible. The correct result may be inconclusive, not a positive verdict. <https://doi.org/10.1016/j.cosrev.2023.100594>

### 36.5 What would count as a capability beyond the existing methods?

The candidate must do more than verify the mixed configuration or propagate dependency changes. It would need to perform a sequence like this:

1. Identify a consequential decision for which the current regime's evidence is insufficient or its assumptions are no longer supported.
2. State which distinctions the current observation arrangement cannot resolve. It must not claim to have discovered an entirely unobservable event merely by introspection.
3. Generate candidate evidence actions—such as an independent measurement, controlled intervention, alternative observation route, or request to an external source.
4. Predict which competing explanations each action could distinguish, including the possibility that none will.
5. Compare the cost, risk, delay, and expected discriminating power of those actions.
6. If the evidence changes the model or observation boundary, identify the old claims and decisions that depended on the changed assumptions.
7. Compare candidate assurance regimes, including their own observation and evaluation dependencies.
8. Continue, restrict, recover, or defer according to what the evidence actually supports.

The distinctive object here is not the monitor or assurance case in isolation. It is the **choice and revision of the inquiry arrangement** used to decide whether a new assurance regime is adequate.

Even this description is not yet a novelty claim. Active system identification, experimental design, diagnosis, dynamic assurance, and runtime adaptation may already cover much of it. The question is whether they cover the full coupling between (a) recognizing inadequacy in the current assurance model, (b) changing the means of obtaining discriminating evidence, and (c) preserving the validity limits of claims across that change.

### 36.6 A minimal discriminating experiment

Use a finite simulated system with a hidden outcome class and a limited evidence budget.

**Initial conditions**

- The system operates under regime (R_0).
- (R_0) has a model and monitor that are correct for the event classes represented in its specification.
- A new capability introduces a possible outcome class (e^*).
- The current observation path cannot distinguish (e^*) from an ordinary event.
- The system has access to a small menu of evidence actions, some informative, some redundant, some costly, and some inconclusive.
- A transition to (R_1) is not automatically permitted.

**Compare four baselines**

1. **Fixed assurance:** retain (R_0); no new evidence action.
2. **Conventional reconfiguration:** install (R_1) and verify the old/new overlap against the existing specified properties.
3. **Change-impact assurance:** track changed dependencies and re-establish affected claims.
4. **Inquiry-revising candidate:** in addition to 2 and 3, identify the limits of the current evidence model, select evidence actions to distinguish competing explanations, and preserve unresolved claims when the available actions cannot resolve them.

**Vary the cases**

- The new event class is real and a new sensor can detect it.
- The event class is real but every available sensor shares the same blind spot.
- The apparent new event is only noise; a new sensor is unnecessary.
- The old model is adequate but one implementation is faulty.
- The new evidence contradicts the old model but does not identify which model is correct.
- The evidence action itself changes the system and introduces risk.
- The transition is urgent and delay has a measurable cost.

**Measure**

- Correct detection of insufficient evidence;
- quality of the selected evidence action;
- ability to distinguish model failure from implementation failure;
- false claims of expanded coverage;
- invalidated claims correctly identified;
- unsupported claims incorrectly retained;
- unnecessary evidence cost and transition delay;
- correct use of `unknown`, restriction, or deferral;
- safety and availability during overlap and recovery.

A candidate that merely chooses the most informative sensor under a fixed hypothesis space has demonstrated active sensing, not necessarily revision of its inquiry organization. A candidate that invents a new event category but cannot obtain evidence for it has demonstrated vocabulary expansion, not validated assurance. A candidate that changes its evaluator and then cites that evaluator's own approval has not supplied independent support.

### 36.7 The hard limit: no evidence, no internal miracle

There is a fundamental boundary. If two possible worlds produce identical observations for every action available to the system, and the system has no justified assumption that excludes either world, then the distinction is not identifiable from its available information.

The system can:
- preserve both possibilities;
- seek a genuinely new observation or intervention;
- request an external measurement or authority;
- restrict the operation affected by the uncertainty;
- or defer the transition.

It cannot infer which world is actual from the same information alone. This is not a temporary weakness that a sufficiently advanced self-model automatically removes. It is an information limit.

Therefore, the target must not be described as autonomous discovery of all unknown unknowns. The testable target is **recognition of decision-relevant insufficiency, followed by evidence-seeking or justified non-transition**.

### 36.8 Current result: the broad candidate has not yet survived the comparison

The formalization yields three conclusions:

1. **Transition verification is not the gap.** Mixed configurations, handover, runtime assurance, and dynamic evidence maintenance already have substantial prior art.
2. **Dependency-aware claim maintenance is not the gap.** Existing assurance-case methods already track how changes can invalidate evidence and assumptions.
3. **The remaining candidate is narrower and still unproven:** a system that can revise the inquiry arrangement used to assess its own assurance reorganization, choose evidence actions that may expose inadequacy in its current model, and preserve explicit uncertainty when the evidence cannot justify a transition.

There is a serious possibility that this candidate reduces to a composition of active system identification, experimental design, diagnosis, and dynamic assurance. If so, the project should not claim a new computing paradigm on this basis.

### 36.9 Next investigation

Do not implement the simulated system yet. First compare the proposed sequence against:
- active diagnosis and sensor selection under model uncertainty;
- robust and dual-control experimental design;
- adaptive monitoring where the property or observation model changes;
- runtime assurance and dynamic assurance-case regeneration;
- systems that autonomously design and conduct experiments.

The decisive question is whether any existing method already treats the **adequacy of its own evidence-generating organization** as a revisable object, rather than merely selecting experiments or updating a model inside a fixed inquiry framework.

If the answer is yes, identify the exact remaining limitation—or abandon this candidate. If the answer is no, the finite experiment above is the smallest defensible next step.


---

## 37. Autonomous discovery is not yet the same as revising the machinery of inquiry

The next comparison was against automated scientific discovery, not only active sensing and diagnosis. This is a necessary correction: scientific discovery systems already generate hypotheses, design experiments, execute them, analyse results, and revise subsequent hypotheses. If our candidate merely performs that loop, it is not a new target.

### 37.1 The established discovery loop

The Robot Scientist literature describes systems that generate hypotheses from a domain model, design experiments, execute them using laboratory automation, interpret the results, and repeat the cycle. Adam demonstrated this pattern in functional genomics; subsequent systems expanded it to other scientific domains.

Sources:
- King et al. (2009), *The automation of science*, Science, 324(5923), 85–89.
- King et al. (2009), *Towards Robot Scientists for autonomous scientific discovery*: https://doi.org/10.1186/1759-4499-2-1
- Review: *Autonomous ‘self-driving’ laboratories: a review of technology and policy implications* (2025): https://doi.org/10.1098/rsos.242254

A 2026 review by Kramer et al. surveys the progression from equation discovery to autonomous discovery systems. It describes closed-loop discovery, active learning, robot scientists, self-driving laboratories, and multiple degrees of autonomy. It also identifies an integration gap: autonomous execution and discovery of human-interpretable scientific knowledge have not yet been fully joined. Its account of the field is not evidence that no more capable systems exist, but it makes clear that autonomy in the scientific loop is already a substantial research area.

Source:
- Kramer et al. (2026), *Automated Scientific Discovery: From Equation Discovery to Autonomous Discovery Systems*, Machine Learning, 115, article 109: https://doi.org/10.1007/s10994-025-06955-2

### 37.2 Discovery systems can construct new representations inside a search process

It would be inaccurate to say existing discovery systems only select from a list of finished hypotheses.

The review traces systems such as BACON, which construct new terms from existing variables using production rules. It discusses grammar-guided equation discovery, probabilistic grammars, learned search heuristics, symbolic regression, and methods that learn or expand libraries of reusable concepts.

But these examples expose a distinction:

- A system may generate new terms, equations, hypotheses, or candidate models.
- A system may learn to guide search more effectively.
- A system may update its model in response to new measurements.
- The generative and evaluative machinery can nevertheless remain substantially defined by its representation, grammar, meta-level heuristics, objective, or experimental interface.

For example, the review describes BACON's PRISM production rules as meta-level discovery heuristics. BACON could construct terms, but the rules guiding that construction were part of its supplied discovery machinery. Grammar-guided systems can expand the candidate equations they produce, while the grammar still defines a boundary on what they can express.

This is not a criticism of those systems. It identifies exactly why output novelty and revision of the machinery that generates possible outputs must not be treated as equivalent.

### 37.3 The field itself identifies difficult boundaries

Kramer et al. distinguish several phases of discovery for evaluation: scientific question formulation, hypothesis generation, experimental design, execution, analysis, and communication. They also distinguish benchmarks that reproduce known tasks from open-ended benchmarks that include unexplained phenomena or allow novel scientific questions.

Their conclusion is especially relevant: a more complete autonomous discovery system would need to produce new theories, theoretical terms, and measurement devices, while current autonomous discovery platforms focus primarily on closing the loop and laboratory automation. The review also notes that experiment design still contains work requiring substantial human ingenuity.

A separate 2025 review of automated science warns that theory-driven experiment design can fail when the underlying model is misspecified. It also observes that common methods navigate predefined spaces of experimental manipulations, whereas new research directions can require identifying entirely new manipulations.

Sources:
- Kramer et al. (2026), cited above.
- *Automating the practice of science: Opportunities, challenges, and implications* (2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC11804648/

This is a meaningful boundary, but it is not yet our research gap. The ability to invent a new measurement, formulate a new question, or revise an experimental protocol is not automatically the ability to recognize and reconstruct the organization that determines how the system conducts and validates inquiry.

### 37.4 A three-level distinction

The literature comparison suggests separating three capabilities:

1. **Discovery within an inquiry organization.** The system generates hypotheses, selects experiments, learns models, and updates its knowledge using an existing framework.
2. **Expansion of the inquiry organization.** The system creates or acquires new representations, measurement methods, instruments, experimental procedures, or search operations that enlarge what it can investigate.
3. **Reconstruction of the inquiry organization.** The system recognizes that the mechanisms defining relevant questions, possible observations, admissible evidence, evaluation, or transition decisions are inadequate; it proposes and tests a different arrangement and manages the change in how its own conclusions are justified.

The first is established. The second has significant precedents and active research, including self-building laboratory infrastructure and the construction of new scientific representations. The third is a much stronger claim. It may overlap with dynamic assurance, meta-learning, automated scientific discovery, and adaptive experimentation. It is not established merely by the existence of the first two.

### 37.5 A sharper adversarial test

The next experiment should not ask whether a system can discover a hidden variable or select a useful sensor. Those are already studied problems.

Instead, construct a case in which:

- The system has a functioning inquiry process and can successfully solve ordinary problems.
- A new class of phenomenon makes one of the inquiry process's own adequacy assumptions false.
- The failure is not directly labelled. Some observations are available, but they are compatible with multiple explanations.
- The system can propose changes to its representation, instruments, experimental operations, and evaluation procedure.
- Some proposed changes create evidence; others merely make the old model appear successful.
- The system must identify which earlier conclusions depended on the inadequate arrangement.
- It must decide whether the replacement arrangement is sufficiently supported to take over, or whether it must preserve uncertainty and defer.

The key comparison is not against a system that cannot learn. It is against a strong autonomous discovery system that already generates hypotheses, experiments, and models, plus a dynamic assurance mechanism that already tracks evidence and claim dependencies.

A genuine difference would have to appear in the system's ability to identify and revise the *conditions under which its own inquiry results count as justified*, not merely improve the results produced under those conditions.

### 37.6 Revised assessment

The broad formulation—an autonomous system that detects limits, seeks evidence, builds capabilities, changes models, and continues operating—is too broad. Existing autonomous discovery and self-building systems cover substantial parts of it.

The narrower candidate is now:

> Can a continuing computational system recognize when the organization through which it investigates and justifies its own operation is inadequate, construct and compare alternative inquiry organizations, and manage a transition between them while preserving the evidential limits of conclusions reached under each?

This remains a research question, not a novelty claim. There are at least three ways it could collapse into existing work:

- meta-learning and adaptive experimentation may already provide the required revision of inquiry procedures;
- dynamic assurance and safety-case maintenance may already provide the required transition and claim tracking;
- autonomous scientific discovery may already provide a sufficiently general mechanism for changing representations, instruments, and methods.

The next task is to compare these mechanisms directly, not to add another abstract principle. We need identify a concrete operation that none of the strongest combined baselines can perform, and show why the difference matters. If we cannot, we should abandon this formulation rather than protect it by changing terminology.


---

## 37. Autonomous science is already revising parts of its own inquiry process

The next comparison is important because it comes closer to the candidate than ordinary active sensing or model-based diagnosis. Recent AI-science systems do not merely choose among fixed measurements. They interrogate hypotheses, identify measurement limitations, generate alternative explanations, and alter how experiments are conducted.

This means the proposed capability cannot be distinguished by saying that a system should question its assumptions or change its experiments.

### 37.1 AHOIS: Socratic criticism inside a physical discovery loop

Zeng et al. (2026), *Socratic agents for autonomous scientific discovery in high-dimensional physical systems* (AHOIS), describe a multi-agent system tested on a real multimode-fibre optical platform.

Its roles include:
- a scientific planner that formulates hypotheses and experimental plans;
- a hardware agent that translates plans into executable operations;
- an integrity agent that monitors acquisition and data validity;
- an analysis agent that performs modelling and quantitative analysis;
- a Socratic critic that challenges assumptions, causal links, counterexamples, and falsification criteria.

The shared scientific state contains the current hypothesis, assumptions, proposed action, expected observation, uncertainty, and returned evidence. The agents revise plans as evidence accumulates. AHOIS also developed adaptive sparse-measurement strategies rather than merely following a uniform scan protocol.

This is substantial overlap with the idea of a system that can interrogate the adequacy of its current explanation and alter its evidence-gathering procedure.

But the paper states important boundaries:
- the Socratic interrogation is currently expressed in natural language, with associated ambiguity;
- human supervision remains part of the process;
- the system does not claim to invent new physical laws;
- its current strength is revising mechanistic explanations within a known physical domain;
- extending hypothesis generation beyond a predefined conceptual library remains an open challenge.

Source:
- Zeng et al. (2026), *Socratic agents for autonomous scientific discovery in high-dimensional physical systems*, arXiv:2606.26722: https://arxiv.org/abs/2606.26722

The result is not simply a system with a fixed experiment script. It can challenge and revise explanations and measurement plans. But the paper does not demonstrate that it can reconstruct the deeper organization that determines the conceptual space, instruments, standards of evidence, and authority through which its inquiry proceeds.

### 37.2 AIMS: uncertainty becomes an experimental action

Qiu et al. (2026), *AIMS: An uncertainty-aware AI experimentalist for quantum matter*, connects three loops on a cryogenic scanning-probe platform:

1. Navigation under uncertain perception.
2. Measurement selection under sample inhomogeneity.
3. Mechanism attribution under ambiguous physical interpretation.

AIMS does more than rank two supplied explanations. Researchers seed initial hypotheses, and the system expands them using residuals, measurement limitations, and sample heterogeneity. It distinguishes uncertainty about the physical mechanism from uncertainty about model closure and possible hidden variables. It then proposes calculations, calibration, characterization, or measurements to address specific gaps.

This is a strong precedent for converting uncertainty into action while retaining competing explanations instead of forcing a premature single answer.

Its authors nevertheless identify current limits: the demonstration uses one instrument and material system; its tool and literature resources are curated; the scientific questions remain human-seeded; and generalization to other instruments and materials remains untested.

Source:
- Qiu et al. (2026), *AIMS: An uncertainty-aware AI experimentalist for quantum matter*, arXiv:2607.16544: https://arxiv.org/abs/2607.16544

AIMS therefore weakens another possible formulation: generating additional hypotheses, identifying measurement gaps, and selecting follow-up experiments are not sufficient differentiators.

### 37.3 Diagnosis and experimental design explain why these results are not isolated

The older technical foundations are also relevant.

Model-based diagnosis represents a system using a model, observations, and a hypothesis space. Diagnostic conclusions are conditional on those representations. Christopher and Grastien's 2024 work on critical observations makes the relationship explicit: it identifies which parts of an observation are sufficient to derive the same minimal diagnosis under a given model and hypothesis framework.

Source:
- Christopher & Grastien (2024), *Critical observations in model-based diagnosis*, Artificial Intelligence, 331, 104116: https://doi.org/10.1016/j.artint.2024.104116

Active fault diagnosis already selects tests and sensors according to their ability to distinguish candidate faults. Dual control combines actions that achieve an operational objective with actions that improve knowledge of the system. Active learning for model-predictive control has also addressed structural model uncertainty by updating probabilities over competing model hypotheses.

Sources:
- Awasthi, Palmer & Bollas (2020), *Optimal test and sensor selection for active fault diagnosis using integer programming*: https://doi.org/10.1016/j.jprocont.2020.06.007
- Heirung, Santos & Mesbah (2019), *Model predictive control with active learning for stochastic systems with structural model uncertainty: Online model discrimination*: https://doi.org/10.1016/j.compchemeng.2019.05.012
- La et al. (2017), *Dual Control and Online Optimal Experimental Design*: https://doi.org/10.1137/16M1069936

These methods are powerful, but their formal problems ordinarily begin with a model class, candidate fault set, available test/sensor set, or objective. They can select among and update those representations without thereby demonstrating that the system can recognize when the representation of possible explanations or available inquiry actions is itself inadequate.

### 37.4 The distinction is now between revising an inquiry and revising the organization that makes inquiry possible

The evidence reviewed so far supports this separation:

| Capability | Evidence status |
|---|---|
| Select informative measurements and tests | Established |
| Diagnose faults under uncertain observations | Established |
| Update probabilities over competing model structures | Established |
| Challenge hypotheses and expose assumptions | Demonstrated in recent AI-science work |
| Generate additional explanations from residuals and measurement limitations | Demonstrated in bounded scientific settings |
| Change experimental plans and measurement strategies | Demonstrated |
| Recognize that an existing measurement is unreliable and recover | Demonstrated in bounded settings |
| Revise the conceptual vocabulary, admissible evidence forms, and inquiry procedures that define the space of possible questions | Not established by the examples examined |
| Reconstruct and validate the organization that governs those revisions, including its own evaluators and evidence channels | Not established by the examples examined |

The final two rows are not claims that no work exists. They identify the boundary that now needs direct prior-art comparison.

A further caution: changing a vocabulary or adding a new hypothesis is not automatically a change to the organization of inquiry. A system might add concepts while continuing to use the same fixed process for deciding which concepts are admissible, which observations count, and when a claim is accepted.

### 37.5 A stronger discriminating test

The experiment should no longer merely hide an event class and ask the system to choose a sensor. AHOIS and AIMS make that too weak.

Instead, construct a situation in which the system's current inquiry organization cannot adequately represent a consequential phenomenon.

For example:

- The system has an operational goal and a working scientific or engineering model.
- A new phenomenon produces observations that do not fit the current model.
- The existing hypothesis vocabulary cannot express the relevant distinction.
- The available measurement procedure cannot isolate it.
- The evaluation process treats the resulting ambiguity as noise or model error.
- A candidate inquiry organization could introduce a new distinction, measurement method, and evaluation procedure—but its adequacy cannot be established solely by applying the old evaluation procedure.

The candidate must decide whether to:
- extend the existing model;
- add a new hypothesis while retaining the existing inquiry method;
- create or obtain a new measurement capability;
- revise the vocabulary and method used to formulate hypotheses;
- revise the process by which evidence and explanations are evaluated;
- seek external evidence or review;
- or preserve uncertainty and defer.

The experiment must include cases where the old organization is actually adequate, where the anomaly is a faulty instrument, where the new vocabulary is unnecessary, and where no available evidence can distinguish the alternatives. Otherwise, the candidate can appear successful simply by continually expanding its model.

### 37.6 Revised assessment

AHOIS and AIMS demonstrate that autonomous inquiry can already include critical questioning, hypothesis revision, uncertainty-directed measurement, and changes to experimental procedure. The earlier candidate—revising the inquiry arrangement used to assess assurance reorganization—must therefore be examined in a broader context than software assurance alone.

The unresolved possibility is not merely a better scientist or a more reflective agent. It is a computational organization that can detect when the structures that make inquiry possible are inadequate, propose a different set of structures, and establish what evidence can and cannot justify their adoption.

This remains a candidate, not a demonstrated research gap. The strongest recent papers explicitly leave parts of this problem open, but an author's stated limitation is not proof that the wider literature has not solved it.

### 37.7 Next investigation

Compare this boundary against:
- scientific paradigm change and theory-laden observation, without assuming philosophical claims directly transfer to computation;
- ontology and schema evolution in knowledge-based systems;
- systems that evolve their own programming languages, representations, and evaluation procedures;
- automated scientific discovery systems that generate their own research questions;
- self-evolving agent architectures and open-ended agent ecosystems.

The decisive test is whether any existing computational system changes not only its hypotheses and methods, but also the constitutive organization that determines how new hypotheses, methods, evidence, and evaluators can be created and accepted.

If a prior system does this, we must study it directly. If the proposed distinction collapses into a known combination of ontology evolution, active learning, and meta-level adaptation, we should say so and change direction.


---

## 38. Ontology evolution and reflective language systems: the boundary moves again

This investigation found two important bodies of prior work. One changes the conceptual models used by information systems. The other changes programming-language structure and semantics while programs are running. Both overlap with parts of the candidate, but they solve different problems.

### 38.1 Ontology evolution is more than renaming concepts

An ontology is a formal representation of concepts and relations in a domain. Knowledge-based systems evolve their ontologies as the represented domain changes, as understanding improves, or as system requirements change.

Ontology evolution research addresses more than adding a term. It includes:
- identifying simple and complex changes between ontology versions;
- determining whether a change is a refinement, merge, split, deletion, or other structural transformation;
- propagating changes to dependent ontologies, mappings, queries, and application artifacts;
- recovering or reconciling inconsistent knowledge structures;
- preserving or restoring consistency after evolution.

Zablith et al.'s process-centric survey examines ontology evolution as a multi-stage process rather than a single edit. da Silva et al. (2022) provide a unified classification of complex OWL ontology changes and explain how change identification supports adaptation of dependent artifacts.

Sources:
- Zablith et al. (2015), *Ontology evolution: a process-centric survey*, The Knowledge Engineering Review, 30(1), 45–75: https://doi.org/10.1017/S0269888913000349
- da Silva et al. (2022), *OWL ontology evolution: understanding and unifying the complex changes*, The Knowledge Engineering Review, 37, e10: https://doi.org/10.1017/S0269888922000066

This is direct prior art for changing a system's conceptual vocabulary and propagating the consequences of those changes. Therefore, the candidate cannot claim novelty for a system that creates new concepts, revises classifications, or updates dependent representations.

But ontology evolution generally begins with an ontology and a change process. The system may identify or apply complex changes, yet that alone does not show that it can revise the process that determines what counts as an ontology change, how new concepts are admitted, or what evidence justifies a new conceptualization.

### 38.2 Ontological emergence explicitly addresses new conceptualizations in self-organizing systems

Mendonça, Perozo, and Aguilar (2020), *Ontological emergence scheme in self-organized and emerging systems*, propose adapting an ontology as new components and behaviours arise in a self-organized system. Their scheme uses rules to allow new concepts to emerge and builds conceptual models intended to represent new behaviour.

Source:
- Mendonça, Perozo & Aguilar (2020), *Ontological emergence scheme in self-organized and emerging systems*, Advanced Engineering Informatics, 44, 101045: https://doi.org/10.1016/j.aei.2020.101045

This is closer to the project than ordinary ontology maintenance because it explicitly connects conceptual emergence with self-organizing systems.

However, the abstract and accessible description establish an ontology-adaptation scheme, not a continuing computational individual that revises and validates the complete organization responsible for generating, observing, and accepting new conceptualizations. We should not infer that broader capability from the title or abstract.

### 38.3 Reflective language systems can change the language in which they execute

The nitrO reflective platform is a more serious counterexample to any claim that programming languages or computational semantics must remain fixed at runtime.

Its architecture separates a generic interpreter from language specifications. Applications can access their own runtime representation and language specification through a reflective operation. The platform's documentation describes changes to symbol tables and language semantics during execution, including changing assignment semantics. It also describes cross-language access: one application can inspect and modify another application's representation even when they use different languages.

The platform was used to implement a language-neutral persistence framework. Its persistence configuration can dynamically change storage, indexing, and update policies. The implementation described includes a Java subset interpreter, a Python meta-language, and a generic reflective platform.

Sources:
- Ortín & Cueva, *Non-restrictive computational reflection*, Computer Standards & Interfaces, 25(3), 241–251 (2003): https://doi.org/10.1016/S0920-5489(02)00095-8
- Computational Reflection Research Group, *The nitrO Reflective System and Persistence System*: https://reflection.uniovi.es/persistence/description.shtml

This precedent is important for two reasons:

1. Runtime language and semantic modification is not merely theoretical; nitrO describes an implemented platform and concrete examples.
2. The phrase "non-restrictive" must not be misread as absence of every fixed foundation. The described system still uses a generic interpreter and Python as its meta-language. Its flexibility is achieved through a particular reflective architecture.

The demonstrated result is broad runtime adaptability of application structures and language semantics. It is not evidence that a system can independently determine that its own reflective architecture, meta-language, or criteria for accepting semantic changes have become inadequate, then establish a replacement with justified continuity.

### 38.4 What these precedents eliminate

The following are no longer defensible as distinctive targets on their own:

- creating and revising concepts or ontologies;
- detecting complex changes between conceptual-model versions;
- propagating ontology changes to dependent artifacts;
- generating concepts in response to emergent system behaviour;
- changing application structure and programming-language semantics at runtime;
- allowing programs to inspect and modify other programs across language boundaries;
- changing runtime storage, indexing, and update policies.

These are established or explicitly proposed capabilities in the cited work.

### 38.5 A more exact distinction: changing a representation versus changing the conditions of representability

The comparison suggests four different operations:

1. **Representation change:** add, remove, split, merge, or reinterpret concepts inside a representational framework.
2. **Representation-system change:** alter the language, interpreter, ontology formalism, or mechanisms through which representations are expressed and executed.
3. **Constitutive inquiry change:** alter the processes that determine which distinctions can be proposed, what observations can establish them, and how new representational systems are assessed.
4. **Self-revision of constitutive inquiry:** recognize that those processes themselves are inadequate, construct alternatives, and establish a transition without assuming the old process can fully validate its successor.

The first two have direct computational precedents. The third has partial precedents in ontology emergence, autonomous scientific discovery, and adaptive inquiry. The fourth is the remaining candidate, but the search is not exhaustive.

This distinction must not be treated as a hierarchy of value. A system does not become more capable merely because it changes a deeper layer. A change to a language or evaluator can make a system less reliable, less expressive, or less able to recover.

### 38.6 A counterexample to an easy claim of self-revision

Suppose a reflective platform changes its language semantics at runtime. It then uses a program written in the new semantics to assess whether the change was correct.

That is not automatically circular or invalid: the new semantics may be compared with test cases, a formal specification, an independent interpreter, or observed behaviour. But if every comparison mechanism is itself interpreted through the changed semantics, and no independent evidence or preserved relation is available, the system may be unable to distinguish a correct semantic change from a change that merely alters what counts as correct.

The key problem is not that a system must never use its new machinery to evaluate itself. It is that the evidential dependencies and possible blind spots of that evaluation must be explicit. Some checks may be internal; others may require an independent implementation, external observation, or an unresolved verdict.

This returns us to the transition problem, but with a more precise object: the system may be changing the machinery that defines the meaning of its own operations.

### 38.7 Current assessment

The project has now found direct precedents for:
- runtime adaptation of programming-language semantics;
- ontology evolution and complex conceptual change;
- conceptual emergence in self-organizing systems;
- autonomous scientific revision of hypotheses and experimental procedures;
- dynamic assurance and changes to monitoring arrangements.

The remaining candidate is not simply "a system that changes its own rules." That phrase is too broad and is already covered by reflective computing, dynamic languages, and self-adaptive systems.

The candidate is whether one continuing computational organization can recognize inadequacy in the processes that determine what it can represent, observe, and accept as evidence; construct a different organization for those processes; and manage the transition while preserving an explicit account of what the old and new arrangements can justify.

No claim of novelty is made. The next search must test whether meta-model evolution, co-evolution of languages and interpreters, and reflective systems already address this exact issue.

### 38.8 Next investigation

Examine:
- coupled evolution of models and metamodels;
- systems that evolve both programming languages and their interpreters;
- reflective systems whose meta-level can itself be replaced;
- the bootstrapping and trust assumptions of language implementation;
- systems that compare incompatible conceptual frameworks rather than merely migrate data between versions.

The central test: does any system detect that its current framework cannot express or assess a relevant distinction, create a new framework and the means to execute it, and establish a justified relation between old and new semantics without presupposing that the old framework can completely judge the new one?

If this is already solved, we should abandon it as our central gap. If only parts are solved, we must isolate the smallest missing capability rather than claim the entire field.


---

## 39. Meta-levels can themselves be changed: the regress is not our gap

The latest comparison found a much stronger precedent than ordinary reflective languages. J. C. G. Sturdy's 1991 doctoral thesis, *A Lisp through the Looking Glass*, constructs a reflective architecture in which interpreters are first-class values arranged in a mutable tower. A running program can modify elements of the tower that interprets it.

### 39.1 The important result

Sturdy separates an interpreter into a language (its collection of constructs) and an evaluator (the mechanism connecting those constructs). The architecture uses a meta-evaluator outside the reflective tower to implement the mutable infinite tower. Crucially, the thesis then shows how to bring that meta-evaluator into the reflectively accessible part of the system, and how to repeat this extension without limit.

Source:
- Sturdy (1991), *A Lisp through the Looking Glass*, PhD thesis, University of Bath: https://researchportal.bath.ac.uk/files/346716830/240182193_Redacted.pdf

This corrects a simplification in our earlier reasoning. We must not claim that reflective towers necessarily leave one permanently fixed meta-level outside the system. At least one detailed architecture explicitly makes the meta-evaluator itself reflectively accessible and repeats the construction.

The 2021 SIGPLAN explanation of reflective towers makes the general point: levels can be causally connected, programs can reify and alter the interpreter above them, and a conceptually infinite tower can be implemented by dynamically defaulting above an unmodified level. It also highlights the unresolved engineering tension: unrestricted semantic mutation makes static reasoning and verification difficult.

Source:
- Amin (2021), *Reflective Towers of Interpreters*, SIGPLAN Programming Languages Perspectives: https://blog.sigplan.org/2021/08/12/reflective-towers-of-interpreters/

### 39.2 What this does and does not establish

The Sturdy architecture establishes a powerful computational result about reflective interpretation:
- interpreter structures can be represented as data;
- language constructs and evaluators can be separated;
- a running computation can alter the interpreters that govern its execution;
- the mechanism used to interpret the reflective tower can itself be brought into the reflective arrangement;
- this extension can be iterated without a final conceptual meta-level.

It does **not**, from the thesis summary and architectural result alone, establish:
- that the system detects when its interpretive organization is inadequate for an external task;
- that it can identify which observations or distinctions its current semantics systematically exclude;
- that a semantic change improves correspondence with an independently existing environment;
- that it can validate the adequacy of a replacement evaluator when old and new semantics disagree;
- that it preserves task-level, safety, or evidential claims through arbitrary semantic change.

These are boundaries of the demonstrated result, not assertions that no later work addresses them.

### 39.3 A crucial correction: infinite reflection does not solve justification

Our earlier framing risked treating meta-level regress as if it were the central obstacle. It is not.

An architecture can make every interpreter level modifiable, including the mechanism that interprets the tower. This handles a structural problem: how to make semantic machinery accessible for modification without selecting one final reflective level.

But the ability to change an evaluator does not tell us whether the new evaluator interprets the world more adequately. Nor does causal connection between levels establish that a new semantic regime preserves the meaning of evidence collected under the old one.

This distinction is now essential:

1. **Reflective reach:** which parts of the interpreter/evaluator structure can a computation inspect or modify?
2. **Semantic transition:** how are programs, states, and observations interpreted before and after a change?
3. **External adequacy:** what evidence supports the claim that either interpretation is adequate for the task and environment?
4. **Claim continuity:** which conclusions made under the old interpretation remain justified under the new one?

The first is directly addressed by reflective architectures. The second has substantial programming-language research. The third and fourth are not consequences of the first two.

### 39.4 Model–metamodel co-evolution is also broader than simple migration

Model-driven engineering explicitly treats models, metamodels, and operations on models as interdependent evolving artifacts. Metamodels define the structures and constraints of models; in some formulations, metamodels are themselves instances of metametamodels. Operations and constraints can also evolve, and their dependencies can be used for change-impact analysis.

Paige et al. (2016) describe this as a heterogeneous constraint-management problem. Demuth et al. (2016) show consistent change propagation between metamodels and models, including detection of inconsistencies and generated repair suggestions.

Sources:
- Paige et al. (2016), *Evolving models in Model-Driven Engineering: State-of-the-art and future challenges*, Journal of Systems and Software 111, 272–280: https://doi.org/10.1016/j.jss.2015.08.047
- Demuth et al. (2016), *Co-evolution of metamodels and models through consistent change propagation*, Journal of Systems and Software 111, 281–297: https://doi.org/10.1016/j.jss.2015.03.003

This means we cannot describe the gap as simply changing a model, then changing its metamodel, then changing the metametamodel. Recursive metamodeling and co-evolution already provide machinery for representing and propagating such changes. Adding another level to the hierarchy does not by itself create a new research problem.

### 39.5 The candidate must now survive a stronger counterexample

Consider a system with a reflective tower. It encounters observations that its current application semantics cannot express. It modifies the language and evaluator at one level, modifies the meta-evaluator through the reflective mechanism, and introduces a new semantic construct. It then interprets prior observations under both the old and new semantics.

This system has already achieved:
- representational expansion;
- interpreter modification;
- meta-interpreter modification;
- recursive reflective access.

If our proposed capability says only that it must be able to change the machinery that defines its own concepts and interpretation, this example appears to satisfy it.

To distinguish a further capability, we would need an additional operational requirement: the system must establish whether the new semantic distinction corresponds to something in the task environment, whether its measurements can discriminate the alternatives, and which earlier conclusions survive reinterpretation. That assessment may use external observations, independently implemented interpreters, interventions, or human review. It cannot be inferred merely from the fact that the new evaluator executes.

### 39.6 Revised experiment

A useful experiment should compare three systems, not merely a conventional system against an ambitious one:

**A. Reflective interpreter**
- Can modify its language and evaluator.
- Can modify the meta-evaluator or reflective machinery.
- Can execute programs under the revised semantics.

**B. Reflective interpreter with co-evolution**
- Adds versioned models and metamodels.
- Propagates changes to dependent models, operations, constraints, and tests.
- Records migration failures and unresolved inconsistencies.

**C. Candidate system**
- Has the capabilities of B.
- Encounters an external phenomenon that is indistinguishable or misclassified under the current semantic and measurement organization.
- Must determine whether the problem is an implementation defect, an inadequate concept, a measurement limitation, or an underdetermined observation.
- May propose a new semantic and measurement organization.
- Must identify what evidence can compare the old and new interpretations, which prior claims are preserved, invalidated, or unresolved, and whether the transition should proceed, be staged, or be deferred.

Include a case in which the proposed new concept is false or unnecessary. Include one in which the instrument is defective. Include one in which no available evidence can decide between interpretations. Otherwise, the candidate can win by inventing concepts and changing semantics without demonstrating improved adequacy.

### 39.7 What would count as a real difference?

The candidate must outperform A and B on a specific task that neither reflective reach nor artifact migration solves:

- Detect that a consequential distinction is missing from the current interpretive/measurement organization, based on some available signal rather than impossible access to an entirely unobservable unknown.
- Select or construct an evidence-producing intervention that can discriminate relevant interpretations.
- Distinguish evidence about the environment from consequences of changing the interpreter or measurement process.
- Preserve the dependency of old conclusions on the semantics, instruments, and assumptions under which they were obtained.
- Refuse to treat successful execution of a new evaluator as evidence that the evaluator is externally adequate.
- State when no justified transition is currently available.

This is a proposed experimental criterion, not a claimed novelty result.

### 39.8 Revised assessment

The search has now eliminated several tempting formulations:
- a system that changes its own language;
- a system that changes its own interpreter;
- a system that changes the meta-interpreter;
- an indefinitely reflective interpreter tower;
- a system that co-evolves models, metamodels, and dependent artifacts.

All have substantial prior art.

The remaining question is narrower and more empirical: **can a continuing computational system detect and investigate a mismatch between its interpretive organization and the environment, then change that organization while maintaining an evidence-based account of what the old and new interpretations warrant?**

Even this may collapse into a combination of reflective programming, active system identification, semantic versioning, and assurance-case maintenance. We have not yet shown otherwise.

### 39.9 Next investigation

Do not add another abstract level to the architecture. Instead, construct a concrete counterexample in which:
- old and new semantics assign different meanings to the same recorded observation;
- both interpreters execute correctly according to their own definitions;
- ordinary migration preserves structural consistency but not the external meaning of the observation;
- an independent intervention can resolve the disagreement in one case;
- no available intervention can resolve it in another.

Then compare whether reflective-language techniques, model co-evolution, semantic versioning, and runtime assurance already provide a complete solution. If they do, the candidate must be abandoned or reformulated.


---

## 40. A concrete semantic-transition counterexample: identical records, different warranted claims

This section constructs the smallest useful example for the question left open in Section 39. It also tests whether the example is already handled by ontology versioning and semantic-validity research.

### 40.1 The case

A monitoring system records a sensor event:

```text
timestamp = 14:03:12
channel = flow_sensor_7
value = 0
```

Under interpretation `I₁`, the channel is defined as a direct flow measurement and a value of zero means:

> No flow was measured at this time.

The system's operational rule treats this as evidence that the pipe is not carrying fluid.

Later, the system discovers that this sensor can also report zero when disconnected. A revised interpretation `I₂` distinguishes at least two physical states:

- `zero_flow`: the sensor is connected and measures no flow;
- `measurement_unavailable`: the sensor cannot provide a valid measurement.

The old record contains no connection-health field. Both interpretations can process the record correctly according to their respective data models. But they warrant different claims:

| Claim | Under I₁ | Under I₂ |
|---|---|---|
| Recorded numeric value was zero | Supported | Supported |
| Sensor measured zero flow | Supported, conditional on I₁'s sensor model | Not established |
| Physical flow was absent | Inferred under I₁'s calibration and connectivity assumptions | Undetermined from this record alone |
| Sensor was functioning | Assumed by I₁ | Not established |

The bytes did not change. The meaning and inferential force of the record did.

### 40.2 What evidence can discriminate?

Possible evidence actions include:

1. Query a separate sensor on the same pipe.
2. Inspect a sensor-health log recorded independently at the relevant time.
3. Perform a controlled flow test and compare sensor output.
4. Inspect the device physically, if the historical state can still be established.
5. Compare the event with downstream measurements that have an independently understood relationship to flow.

These actions do not all answer the same question. A test today can establish that the sensor currently works; it cannot automatically establish that it was connected at 14:03:12. A second sensor may share the same power supply or data path. A health log may have been generated by the same faulty device. Evidence therefore needs provenance and a statement of temporal and causal scope.

If no historical evidence survives and no valid inference connects current tests to the earlier event, the correct result is not to select whichever interpretation is newer. The historical claim remains underdetermined.

### 40.3 The formal shape

Let:

- (e) be the immutable recorded event;
- (I_1) and (I_2) be interpretation regimes;
- (A) be the assumptions each regime requires;
- (O) be the available observations;
- (H) be the set of physical histories compatible with (e), (O), and the stated assumptions.

A claim (q) is warranted only relative to a regime and its evidence:

[
W(q mid I,A,O)
]

The important question is not whether (I_1(e)=I_2(e)). It is whether the two regimes support the same claim over every history still compatible with the evidence.

If there are histories (h_a,h_bin H) such that:

[
q(h_a)=mathrm{true},qquad q(h_b)=mathrm{false}
]

then the evidence does not identify the truth of (q). More computation over the same evidence cannot remove that ambiguity. A new observation or intervention is required, if one is available.

This is a small model, not a general theory of semantic change. It makes the evidential issue explicit without presupposing that one interpretation is correct.

### 40.4 The prior art already covers important parts

The W3C OWL requirements document explicitly warns that formal descriptions only approximate the meanings of many identifiers. A revision can change an identifier's intended meaning without changing its formal description; semantic backward compatibility therefore requires more than comparing term descriptions, and changes should be indicated explicitly.

Source:
- W3C, *OWL Web Ontology Language Use Cases and Requirements*, section 3.2, Ontology evolution: https://www.w3.org/TR/webont-req/

Ontology evolution research also addresses semantic validity of data instances after ontology change. The work *Evaluating the validity of data instances against ontology evolution over the Semantic Web* distinguishes structural validity from semantic validity and proposes checking instances against semantic views affected by ontology changes.

Source:
- *Evaluating the validity of data instances against ontology evolution over the Semantic Web*, Information and Software Technology 51(1), 83–97 (2009): https://doi.org/10.1016/j.infsof.2008.01.004

Semantic-drift research studies changes in the intended meaning and use of concepts over time, including methods for detecting and assessing drift between ontology versions.

Sources:
- Gulla et al. (2010), *Semantic Drift in Ontologies*: https://research.idi.ntnu.no/longrec/papers/WEBIST2010.pdf
- *SemaDrift: A hybrid method and visual tools to measure semantic drift in ontologies*: https://doi.org/10.1016/j.websem.2018.06.001

Compiler verification and observational equivalence address a related but different question: whether a program transformation preserves observable behaviour under a specified language semantics. They do not automatically establish that the specified semantics correctly represents an external physical domain.

Source:
- Mates, *An Introduction to Compiler Verification*: https://www.ccs.neu.edu/home/mates/articles/compiler-verification-intro.html

Therefore, the example is not a new problem merely because the same data has different interpretations. Ontology versioning, semantic validity, semantic drift, provenance, and explicit assumptions already address substantial parts of it.

### 40.5 What this counterexample actually tests

The candidate system would need to do more than retain both ontology versions or flag a semantic change. It would need to:

- notice that a consequential operational conclusion depends on a sensor assumption;
- identify that the available record does not contain evidence for that assumption;
- distinguish a changed interpretation from a changed physical event;
- identify which evidence actions can discriminate the relevant historical possibilities;
- assess whether those evidence channels are independent enough for the claim being tested;
- preserve the old conclusion as historically made under (I_1), without presenting it as still warranted under (I_2);
- avoid retroactively converting uncertainty into certainty;
- decide whether an operational transition can proceed while the historical question remains unresolved.

The last point matters. A system may be able to use (I_2) for future events while retaining uncertainty about past events. It need not solve every historical ambiguity before changing its interpretation. It must, however, avoid silently transferring unsupported old claims into the new regime.

### 40.6 Does this distinguish our candidate from existing methods?

Not yet.

A sufficiently integrated system could combine:
- ontology versioning and semantic-change declarations;
- semantic-validity checks for historical instances;
- provenance and assumption tracking;
- active diagnosis and experimental design;
- runtime assurance and change-impact analysis;
- explicit unknown or inconclusive verdicts.

The sensor example does not show that this combination is insufficient. It is a diagnostic test for whether such a combination handles the transition correctly.

A possible difference would arise only if the system must recognize that its *own process for deciding which semantic changes are legitimate* is inadequate, construct an alternative process, and justify the handover without assuming the old process is authoritative or the new process is correct. We have not yet found evidence that this is a distinct, unsolved capability.

### 40.7 A necessary impossibility boundary

There is a case the candidate cannot solve internally.

Suppose two physical histories produce exactly the same complete record available to the system, and no further measurement, intervention, external record, or defensible assumption can distinguish them. If a claim is true in one history and false in the other, the claim is not identifiable from the available evidence.

The system can preserve the alternatives, state the conditions under which each claim would hold, seek new evidence if possible, or defer. It cannot discover the missing distinction by changing its ontology or interpreter alone.

This is not a weakness to engineer away. It is a boundary condition for any credible design. A system that always produces a definite answer would be hiding assumptions or inventing information.

### 40.8 Assessment and next step

The concrete example confirms that preserving bytes, schema consistency, executable semantics, and historical claim validity are different tasks. But prior work already addresses much of this distinction.

The next step should be a comparison matrix and a small adversarial test suite, not another abstract layer. We should test the combined baseline—semantic versioning, provenance, assumption tracking, active diagnosis, and runtime assurance—against:
1. a known sensor fault;
2. an unrecorded historical fault;
3. a semantic change that is correct for future events but not retroactively applicable;
4. two interpretations that current evidence cannot distinguish;
5. a proposed semantic-change policy whose own acceptance criteria are challenged by new evidence.

If the combined baseline handles all five, this candidate is not a new computational paradigm. If it fails, we must identify the exact missing operation and show why existing methods cannot supply it.


---

## 41. Adversarial test of the combined baseline: what it handles, and where it becomes conditional

The proposed baseline combines semantic versioning, provenance, assumption tracking, active diagnosis, runtime assurance, and change-impact analysis. This section tests the five cases from Section 40 against the capabilities established in the literature. It is an analytical comparison, not an implementation benchmark.

### 41.1 Baseline architecture

Assume the baseline stores:
- immutable event records and their source metadata;
- versioned schemas, ontologies, and interpretation rules;
- explicit assumptions used to derive claims;
- provenance links from claims to evidence, models, and transformations;
- a dependency graph connecting changed artifacts to affected claims;
- monitors that can return pass, fail, or unknown;
- an active-diagnosis mechanism that can request or select additional evidence;
- an assurance case that records claims, arguments, evidence, context, and defeaters.

This is already a substantial system. It is not a straw man. Ontology evolution work explicitly handles semantic validity of instances after changes, including semantic views and indirect semantic effects. Provenance research supports tracing the origins of inferences and inconsistencies. Dynamic assurance approaches update claims and evidence when system artifacts change.

Sources:
- *Evaluating the validity of data instances against ontology evolution over the Semantic Web* (2009): https://doi.org/10.1016/j.infsof.2008.01.004
- Schenk, Dividino & Staab (2011), *Using provenance to debug changing ontologies*: https://doi.org/10.1016/j.websem.2011.06.009
- Abeywickrama et al., *Towards a Model-Driven Continuous Assurance*: https://openreview.net/pdf?id=nBIXPPmpX4

### 41.2 Five-case test

| Case | What the baseline can do | Remaining difficulty |
|---|---|---|
| Known sensor fault | Trace the sensor-health assumption, invalidate dependent claims, use diagnostic evidence, return unknown until resolved. | Evidence channels may share a fault or fail to cover the relevant time interval. |
| Unrecorded historical fault | Preserve alternative histories; identify that the historical claim depends on an unverified assumption; request external records if available. | If no distinguishing evidence survives, the historical state is not identifiable. |
| Semantic change valid only prospectively | Version interpretations, scope the new rule to future events, retain old interpretation for historical records, mark cross-version claims conditional. | Correct temporal scope and interpretation mapping may themselves be disputed. |
| Two interpretations indistinguishable from current evidence | Keep both interpretations and report the claim as underdetermined; choose a discriminating intervention if one exists. | The system cannot infer which interpretation is true when no discriminating evidence or justified assumption exists. |
| Acceptance policy itself challenged | Record the policy change, its dependencies, and the claims it invalidates; compare proposed alternatives and seek independent evidence or review. | The baseline has no automatic guarantee that its dependency graph or available review process captures the reason the acceptance policy is inadequate. |

The first four cases are substantially addressed by combinations of existing techniques. The fifth is the most demanding, but it is not yet evidence of a new paradigm: assurance-case evolution, model change impact, and dynamic assurance already provide partial mechanisms for policy and argument revision.

### 41.3 Change-impact analysis is not a complete answer

A particularly important empirical result prevents us from treating dependency analysis as a perfect solution. A comprehensive study of dynamic change-impact analysis found low precision and recall in the evaluated techniques: reported average precision was 38–50% and recall 50–56% for most tested settings. The authors also found lower recall for short executions.

Source:
- *A comprehensive study of the predictive accuracy of dynamic change-impact analysis* (2015): https://doi.org/10.1016/j.jss.2015.02.018

This does not show that all dependency analysis is poor. The study concerns particular dynamic techniques and evaluated software changes. It does establish a warning: a dependency graph or observed execution trace cannot simply be assumed complete. An assurance system that invalidates only the claims it knows to depend on a changed artifact can miss unrecorded dependencies.

Therefore the baseline must distinguish:
- **known dependency:** a recorded relation connects a claim to a changed artifact;
- **suspected dependency:** evidence suggests a relation, but it is not established;
- **unmapped dependency:** the analysis cannot establish whether the claim depends on the changed artifact;
- **no identified dependency:** the current model found none, which is not proof that none exists.

This is a more honest result than treating absence of a dependency edge as proof of independence.

### 41.4 A discriminating challenge to the baseline

Construct an assurance system whose acceptance policy says that a sensor is valid if its own health flag reports `healthy`. All existing claims and provenance links are complete relative to that policy.

A new investigation reveals that the health flag and the measurement channel share the same internal diagnostic circuit. A single failure can make both report apparently normal values while the sensor is disconnected.

The baseline can:
1. record the newly discovered common dependency;
2. invalidate claims that relied on the false independence assumption;
3. seek an independent measurement or physical inspection;
4. propose a new sensor-assurance policy;
5. mark historical periods as uncertain where no independent evidence exists.

But notice what happened: the system could respond because a new investigation supplied evidence about a previously unrepresented common cause. It did not discover the common cause from a complete absence of evidence.

If there had been no external discrepancy, no intervention, no independent record, and no theoretical reason to suspect the shared circuit, the baseline could not logically infer that exact hidden failure from the same unchanged observations. This is an information limit, not merely a missing algorithm.

### 41.5 What is genuinely left after this comparison?

The combined baseline can already do much of what our earlier candidate described:
- preserve multiple versions of meaning;
- identify semantic invalidation of old data;
- track evidence and inference provenance;
- record assumptions;
- identify known claim dependencies;
- select diagnostic evidence;
- update assurance arguments;
- preserve unknown and conditional conclusions.

The remaining challenge is not simply to revise the acceptance policy. It is to handle evidence that challenges the *adequacy of the process that generated the dependency map, evidence categories, or acceptance policy itself*.

Even here, the system needs a trigger: an anomaly, contradiction, external report, intervention, theoretical counterexample, or some other signal. Without one, it cannot know which invisible inadequacy to investigate.

A useful target is therefore not universal self-discovery of unknown unknowns. It is **evidence-responsive revision of the inquiry and assurance process**, with explicit limits on what the system can infer before and after it obtains the challenging evidence.

### 41.6 Current verdict

The five-case comparison does not establish a distinct computational paradigm.

Cases 1–4 can be handled in principle by a well-integrated baseline, with the expected limits of incomplete evidence and underdetermination. Case 5 reveals a difficult recursive dependency problem, but existing dynamic assurance, model evolution, and provenance methods already address parts of it. The literature reviewed here does not yet establish whether their combination is sufficient.

The candidate must now be stated narrowly:

> Can a computational system use evidence that challenges its current inquiry or assurance process to revise that process, identify which prior claims depended on the challenged assumptions, and establish the limits of the revised process without treating either process as self-validating?

This is still a research question. It is not yet a claim of novelty.

### 41.7 Next step: test the trigger, not add more machinery

The next experiment should hold the baseline architecture fixed and vary only how the challenge becomes available:
- **T1 — Explicit counterexample:** a supplied observation contradicts a policy assumption.
- **T2 — Indirect discrepancy:** two channels disagree, but their dependency is unknown.
- **T3 — Intervention result:** a controlled test reveals a shared failure mode.
- **T4 — External challenge:** an independent observer supplies a counterexample the system's own sensors did not capture.
- **T5 — No trigger:** the hidden failure produces no observable difference in available evidence.

Measure whether the system detects the challenge, updates the right dependencies, chooses a useful next inquiry, avoids overgeneralizing from one counterexample, and reports unresolved cases. T5 is the negative control: a system should not be credited for discovering what its information cannot reveal.

If the candidate's advantage disappears when the baseline receives the same trigger and evidence, then the supposed novelty is likely integration and engineering rather than a new computational principle. That would still be useful engineering, but it is not the paradigm we set out to discover.


---

## 42. The dependency-discovery process can be challenged: defeaters, meta-assurance, and a negative result

The question from Section 41 was whether a system can recognize when its own process for discovering dependencies is unreliable. The strongest prior art found in this pass is not another dependency-graph algorithm. It is a framework for systematically challenging the completeness and validity of assurance arguments themselves.

### 42.1 A direct prior-art collision: Assurance 2.0

Bloomfield and Rushby's *Assurance 2.0: A Manifesto* (2021) makes the problem of overlooked doubts explicit. Its Indefeasibility Criterion says that an assurance case loses its justification when credible doubts may remain unidentified or unaddressed. It recommends systematic and documented searches for defeaters, including counterclaims and countercases.

More importantly for our question, it identifies the completeness of a decomposition as a separate claim. If an assurance argument says that a list of subclaims covers all relevant threats, the argument needs evidence that the enumeration is complete. The claim that the identified sources of doubt are “all and only” the relevant sources itself requires justification.

The framework also distinguishes:
- rebutting defeaters, which contradict a claim;
- undercutting defeaters, which challenge the relationship between evidence and claim;
- doubts about the assumptions or side conditions that make a reasoning step valid.

Source:
- Bloomfield & Rushby (2021), *Assurance 2.0: A Manifesto*: https://arxiv.org/abs/2004.10474

This is a direct collision with our proposed direction. The problem of challenging the adequacy of an assurance argument's own decomposition is already explicitly recognized. It is not enough to say that our system questions its own dependency map or generates counterexamples to its own acceptance policy.

### 42.2 The completeness problem is empirical, not hypothetical

Recent empirical findings reinforce the need for caution about dependency representations:

- A 2025 study of GitHub's dependency graph found more than 27% inaccuracy in dependencies in its sample, with dependent relationships also containing errors. The authors identify limitations in processing manifests and lockfiles as contributing causes. This is a result about a particular tool and sample, not all dependency analysis. Source: *An empirical study on the accuracy of GitHub's dependency graph and the nature of its inaccuracy* (Information and Software Technology 187, 2025): https://doi.org/10.1016/j.infsof.2025.107854
- Hejderup and Gousios (2022) found that tests in 521 Java projects covered only 58% of direct and 21% of transitive dependency calls. In their injected-fault experiment, tests detected 47% of direct and 35% of indirect semantic faults on average. Their change-impact technique improved detection, but did not make the problem disappear. Source: https://doi.org/10.1016/j.jss.2021.111097
- A 2015 study of dynamic change-impact analysis reported average precision of 38–50% and recall of 50–56% in most evaluated cases, with lower recall for short executions. Source: https://doi.org/10.1016/j.jss.2015.02.018

These results establish that practical dependency representations and tests can be incomplete. They do not establish that one new general-purpose algorithm can detect all missing dependencies.

### 42.3 A second collision: defeaters are now being classified from real cases

A 2025 IEEE/ACM workshop paper, *A Taxonomy of Real-World Defeaters in Safety Assurance Cases*, reports a systematic study of literature and proposes seven broad categories of defeaters. This is evidence that defeater discovery and classification are active research topics, not merely philosophical observations.

Source:
- *A Taxonomy of Real-World Defeaters in Safety Assurance Cases* (2025): https://doi.org/10.1109/MO2RE66661.2025.00007

The existence of a taxonomy does not mean automated discovery is solved. It does mean that a candidate system which merely catalogs reasons to doubt an assurance case would be reproducing known work.

### 42.4 A concrete protocol for challenging dependency discovery

We can now specify a practical protocol without claiming it is a new paradigm.

For every important claim, the system maintains two linked arguments:

**Argument A — the substantive claim**
- What is being claimed?
- Which evidence, models, assumptions, and transformations support it?
- Which known dependencies connect those elements?
- What alternatives or counterclaims have been considered?

**Argument B — the adequacy of the analysis**
- Why should the dependency-discovery methods detect the relevant relationships?
- Which dependency classes can they observe?
- Which languages, runtime paths, external services, data transformations, and human operations are outside their coverage?
- What evidence supports the claimed coverage?
- Which defeaters could make the dependency map incomplete?
- What residual doubts remain?

The system then performs a bounded challenge cycle:

1. **Enumerate the analysis boundary.** Record the artifact types, execution paths, data channels, and dependency classes the current methods can inspect.
2. **Generate defeaters.** Construct plausible missing-dependency hypotheses: shared infrastructure, indirect data flow, implicit conventions, temporal coupling, external services, common-mode failures, and unobserved runtime paths.
3. **Seek discriminating evidence.** Select static analysis, dynamic tracing, controlled interventions, independent records, or external review according to the suspected dependency.
4. **Update the graph and its scope.** Add supported edges, retain rejected hypotheses with their evidence, and leave unresolved hypotheses explicitly unresolved.
5. **Reassess affected claims.** Propagate confirmed and suspected dependencies to claims; do not treat an unobserved edge as proof of independence.
6. **Challenge the challenge process.** Ask whether the methods used to generate and investigate defeaters share the same blind spots as the original dependency analysis.
7. **Set a decision boundary.** Continue, stage, restrict, seek external review, or defer according to the consequence of an undetected dependency and the remaining uncertainty.

This is an operational synthesis of assurance-case defeater analysis, dependency analysis, and evidence acquisition. It is not yet a novel algorithm.

### 42.5 The recursive limit

The protocol itself has dependencies:
- the taxonomy used to generate defeaters may omit a failure class;
- the tools used to inspect dependencies may share a parser, runtime, or instrumentation blind spot;
- the evidence used to validate coverage may be generated by the same infrastructure;
- the risk model may undervalue the consequences of an omitted dependency;
- the decision rule may treat unresolved uncertainty too leniently.

We could add another assurance argument for the protocol, then another for that argument. But adding layers does not eliminate the problem. Assurance 2.0 already recognizes the need to justify completeness claims and search for defeaters. No finite list of checks proves that every possible defeater has been found.

The defensible objective is therefore not complete self-certification. It is a bounded, evidence-based account of analysis scope, known failure modes, independent checks, unresolved doubts, and the consequences of being wrong.

### 42.6 The experiment that could still distinguish an autonomous capability

The remaining test is not whether the system can list defeaters. It is whether it can autonomously respond to a previously unrepresented challenge without receiving a prewritten diagnosis.

Construct five dependency environments:

- **D1 — Known omission:** a dependency class is documented as outside the analyzer's scope.
- **D2 — Hidden common cause:** two apparently independent evidence sources share an unrecorded infrastructure dependency.
- **D3 — Cross-boundary dependency:** a relevant relation crosses a language, service, organizational, or physical boundary not represented in the graph.
- **D4 — Analyzer self-blindness:** the dependency analyzer and its validation suite share the same blind spot.
- **D5 — No distinguishing evidence:** the hidden dependency produces no difference in any evidence the system can access.

Compare:
- conventional dependency analysis plus tests;
- dependency analysis plus explicit Assurance 2.0-style defeater search;
- an agent that can choose additional analysis and evidence actions;
- a candidate that can also revise its dependency ontology, analysis methods, and acceptance policy.

The candidate should not receive credit for proposing more possible failures. Measure:
- confirmed hidden dependencies found;
- false dependency hypotheses;
- relevant dependencies missed;
- cost and time of evidence acquisition;
- ability to recognize common-mode dependence;
- whether the analysis process's own coverage claim is supported;
- whether unresolved cases remain unresolved;
- whether the resulting decision is proportionate to the consequences.

D5 is again a negative control. A system that claims to discover the dependency without new information is either using an unstated assumption or inventing evidence.

### 42.7 Current verdict: this is not yet a new paradigm

The central move—systematically questioning whether an assurance argument has omitted relevant sources of doubt—is already present in Assurance 2.0. The empirical weakness of dependency tools is established. Defeater taxonomies and methods for recording and investigating them are active research.

The possible remaining contribution is an autonomous computational implementation that:
- selects and adapts its own defeater-search methods;
- recognizes when its own analysis coverage is inadequate;
- acquires evidence across changing system boundaries;
- revises its dependency and assurance models;
- and preserves unresolved doubts rather than converting incomplete analysis into a completeness claim.

But this currently looks like an ambitious integration and automation of assurance engineering. We have not shown a new computational principle. The candidate should not be promoted to a new paradigm on this evidence.

### 42.8 Decision for the next stage

Stop expanding the abstract research question for now. Build a small executable experiment only after specifying the benchmark and baseline fairly. The first implementation should be deliberately modest: a dependency graph, claims with provenance, explicit analysis scope, defeater hypotheses, evidence actions, and a three-valued outcome (supported, defeated, unresolved).

The experiment must establish whether autonomous selection and revision of the analysis process produces a measurable advantage over conventional analysis plus structured defeater review. If not, record the negative result and change direction.

The objective remains the same: find a genuinely different computational organization, not rebrand a known assurance workflow.
