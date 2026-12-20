# Research Branch: The Collective as a Changing System

**Status:** Exploratory branch; not part of the main research sequence  
**Branch:** `research/systems-of-systems`  
**Question:** Could the relevant unit of computational continuity be a changing collective of autonomous systems rather than one enduring computational entity?

## Why this branch exists

Milestone 007 examined identity through transformation, including cases where systems divide, merge, replace components, or change their boundaries. Those cases raise a further possibility: perhaps the thing whose continuity matters is not always one bounded system. It may sometimes be a collective whose membership and internal organization change.

This is a question to investigate, not a conclusion. The main research direction remains open.

## What existing work already establishes

### 1. Systems-of-systems are a mature field

Maier's foundational account characterizes systems-of-systems through operationally independent constituent systems, managerial independence, geographic distribution, emergent behaviour, and evolutionary development. The two independence properties are particularly important: constituent systems can continue to operate and be managed independently of the collective.

Maier also argues that the architecture of many systems-of-systems is primarily communicative: shared standards and protocols allow independently developed systems to collaborate.

Source: Mark W. Maier (1998), [Architecting principles for systems-of-systems](https://doi.org/10.1002/(SICI)1520-6858(1998)1:4<267::AID-SYS3>3.0.CO;2-D).

### 2. The collective may not have a stable boundary

The AMADEOS work on cyber-physical systems-of-systems explicitly notes that a fixed boundary can be a poor model. In examples such as vehicle-to-vehicle systems, the participating entities change over time. It defines a system-of-systems as independent, operable constituent systems networked together for a period of time to achieve a higher goal.

It also distinguishes directed, acknowledged, collaborative, and virtual systems-of-systems. These differ in the degree of central management, shared purpose, and voluntary cooperation.

Source: Ceccarelli et al. (2016), [Basic Concepts on Systems of Systems](https://doi.org/10.1007/978-3-319-47590-5_1), in *Cyber-Physical Systems of Systems*.

### 3. Self-organization and adaptive reconfiguration are already being studied

A 2025 paper proposes a generic architecture for self-organized adaptive platform systems-of-systems. It discusses dynamic integration and reconfiguration of sub-units, changing operational scenarios, and changes in system behaviour.

However, its scope is specifically physical platforms. The proposed architecture retains a main platform, predefined architectural layers, connectivity infrastructure, governance, and central management. It therefore demonstrates that self-organization and reconfiguration are active research topics, but does not establish that a collective can freely generate and revise its own constitutive organization.

Source: Sitton, Alon & Reich (2025), [Generic Architecture for Self-Organized Adaptive Platform System of Systems](https://doi.org/10.3390/systems13050368).

### 4. Evolution and dynamicity are recognized as distinct concerns

The AMADEOS conceptual framework separates short-term dynamic changes from longer-term evolution. It also treats emergence as potentially beneficial or harmful, expected or unexpected. A collective can acquire system-level properties that do not belong to any one constituent, including system-level safety concerns and new security threats.

This matters because a collective's ability to change is not automatically evidence that it can manage the consequences of its own change.

Source: Ceccarelli et al. (2016), [Basic Concepts on Systems of Systems](https://doi.org/10.1007/978-3-319-47590-5_1).

## Preliminary distinctions

The following terms should not be treated as interchangeable:

- **Subsystem:** a subordinate part of a larger system.
- **Constituent system:** an autonomous system that participates in a system-of-systems while retaining some independent operation.
- **Federation / collective:** a broad descriptive term for multiple systems cooperating; its precise meaning must be specified in any formal model.
- **System-of-systems:** an established engineering concept with specific characteristics, not a synonym for every distributed application.
- **Self-organization:** the emergence or reconfiguration of order through interactions, not necessarily conscious planning or unrestricted self-design.
- **Reconfiguration:** changing connections, membership, or component arrangement; this does not by itself mean changing the rules that govern reconfiguration.

## What this branch does not establish

1. It does not show that a collective is a better unit of identity than an individual system.
2. It does not show that current systems-of-systems can autonomously revise their own governance, protocols, or criteria of membership.
3. It does not show that emergence produces useful capabilities; emergent behaviour can also be harmful or difficult to predict.
4. It does not show that a collective can maintain continuity through arbitrary membership changes.
5. It does not establish novelty. Systems-of-systems engineering, self-adaptive software, autonomic computing, multi-agent systems, and dynamic software architectures must be examined further before any gap can be claimed.

## The unresolved question

Existing systems-of-systems research already addresses independent constituents, dynamic boundaries, emergent properties, interoperability, and evolutionary change.

The narrower question worth testing is:

> Under what conditions, if any, can a computational collective generate, evaluate, and revise the rules and structures by which its constituents are selected, coordinated, replaced, or reorganized—while preserving the conditions that allow the collective to continue functioning?

This question has several separable parts:

1. **Membership:** Who or what can become a constituent, and who determines that?
2. **Coordination:** Can coordination arrangements change without relying on a permanently fixed coordinator?
3. **Constitution:** Can the collective revise the protocols and rules that define its own operation?
4. **Continuity:** What, if anything, persists when membership, coordination, and constitution change?
5. **Assurance:** How can the collective assess changes when the mechanisms doing the assessment may themselves change?
6. **Failure:** Can the collective recover from loss of coordination, incompatible constituents, or a change that destroys a required capability?

## Next examination

Before promoting this branch into the main research, examine:

- distributed systems membership and reconfiguration;
- dynamic software architectures and self-adaptive systems;
- multi-agent systems and decentralized coordination;
- the distinction between emergent organization and externally designed orchestration;
- whether any existing formal models address revision of the collective's own constitutive rules.

The branch should be abandoned, narrowed, or merged into the main line if existing work already answers the question or if the question turns out to be only a restatement of known engineering problems.

## Research discipline

This is an exploratory branch, not a new project doctrine. Do not treat the user's suggestion or the assistant's proposed direction as evidence. Keep the main research sequence unchanged until independent examination justifies a change.


## Further examination: can a collective revise its own rules?

The first examination of multi-agent and self-adaptive systems changes the shape of the question. Several capabilities that might initially look novel are already established research topics.

### 1. Norms can emerge from agent interactions

Morris-Martin, De Vos, and Padget (2019) survey norm emergence in multi-agent systems. They distinguish top-down norms established by an authority from bottom-up conventions that arise through agent behaviour and interaction. They describe a norm life cycle that can include generation, spreading, stability, and evolution.

This is genuine precedent for collective behaviour producing shared conventions. But the paper also identifies open problems: online norm synthesis, stable emergence, generic adaptive frameworks, and the study of more cognitively capable agents. Its design discussion still treats interaction topology, propagation mechanisms, and learning choices as decisions for a system designer. Emergence is therefore not equivalent to unrestricted self-constitution.

Source: Morris-Martin, De Vos & Padget (2019), [Norm emergence in multiagent systems: a viewpoint paper](https://doi.org/10.1007/s10458-019-09422-0).

### 2. Norms and enforcement can be revised at runtime

Dell'Anna, Dastani, and Dalpiaz (2020) propose a mechanism that revises sanctions associated with norms in a normative multi-agent system. It uses execution observations, Bayesian networks, and estimates of agent preferences to adjust sanctions in pursuit of system-level objectives.

This is more than static rule enforcement: parts of the governance regime can change during operation. But the studied mechanism has a defined scope. It revises sanctions for specified norms; its objectives and model assumptions are supplied to the framework. The authors discuss assumptions and limitations, including the treatment of agent preferences as not changing over time.

Source: Dell'Anna, Dastani & Dalpiaz (2020), [Runtime revision of sanctions in normative multi-agent systems](https://doi.org/10.1007/s10458-020-09465-8).

### 3. Adaptation mechanisms can themselves be adapted

Andersson et al. describe a layered architecture for self-adaptive software. A managing subsystem adapts a managed subsystem; the architecture can also include additional managing subsystems that adapt the adaptation logic of other managing subsystems.

This directly challenges any claim that meta-level adaptation is absent from existing software research. However, the existence of multiple adaptation layers does not by itself show that every layer can revise its own goals, authority, evaluation criteria, and means of revision without relying on assumptions fixed elsewhere.

Source: Andersson et al., [Software Engineering Processes for Self-Adaptive Systems](https://software.imdea.org/~alessandra.gorla/papers/Andersson-Processes-SEfSAS213.pdf).

### 4. Distributed membership change is not the same as constitutional change

Raft provides a concrete example of safe cluster membership change. Its joint-consensus approach coordinates transitions between old and new configurations so the cluster can continue serving requests during reconfiguration.

This is a substantial capability, but it is a protocol for changing cluster membership under an already specified consensus mechanism. It does not, by itself, revise the meaning of agreement, the assumptions of the protocol, or the authority by which the protocol is replaced.

Source: Ongaro (2014), [Consensus: Bridging Theory and Practice](https://web.stanford.edu/~ouster/cgi-bin/papers/OngaroPhD.pdf).

## Revised assessment

The branch cannot credibly claim that existing systems lack:
- dynamic membership and reconfiguration;
- bottom-up emergence of conventions;
- runtime revision of rules or sanctions;
- adaptation of adaptation mechanisms;
- multi-layer management and control.

Those are documented research areas.

A possible remaining intersection is the joint treatment of **membership, objectives, governance rules, adaptation mechanisms, and assurance criteria as mutually revisable** in a continuing computational collective. The sources examined so far do not establish that this intersection is unsolved, nor that it forms a coherent problem distinct from existing work.

The distinction is therefore a research lead, not a novelty claim.

## A more discriminating question

Instead of asking whether a collective can change its own rules, ask:

> Which parts of a collective's constitution can be changed by processes inside the collective, which assumptions must remain external or stable for the change to be meaningful, and what happens when those assumptions are also challenged?

This formulation forces the investigation to identify actual dependencies and limits. It does not assume that a system can or should revise everything.

## Next tests

1. Examine formal models of normative multi-agent systems, especially the distinction between regulative norms (rules governing existing actions) and constitutive norms (rules defining roles, powers, and institutional facts).
2. Examine constitutional or institutional change in computational societies: who can propose, authorize, reject, and enforce changes to the rules that define those powers?
3. Compare these models with distributed consensus reconfiguration: identify precisely what is reconfigurable and what is held fixed.
4. Search for work on recursive governance, meta-norms, and revision of norm-creation or norm-enforcement procedures.
5. Look for impossibility results, instability, strategic manipulation, and failure modes—not only successful adaptation demonstrations.

Do not promote this branch to the main research sequence unless these comparisons reveal a well-defined unresolved problem.


## Further examination: institutional and constitutional change

This examination found direct prior work on the modification of the rules that constitute a computational organization. The branch's question must be narrowed again.

### 1. Constitutive norms explicitly govern modification of the normative system

Boella and van der Torre (2004) distinguish:
- **Regulative norms:** obligations, prohibitions, and permissions governing behaviour.
- **Constitutive norms:** rules that establish institutional facts and govern modification of the normative system itself.

Their framework asks how to represent such systems, how to reason about their modification, and how agents act within them. It specifies that a normative system must define how it can be changed, including by whom. Legislative-role agents can introduce or remove norms and institutional categories; ordinary agents can also create particular normative relations, such as contractual obligations.

This is a direct counterexample to any claim that computational collectives cannot formally represent or govern changes to their own constitutive rules.

The authors also state important scope limits: their model uses a static rule-based representation and considers only a limited set of games. It is a formal framework for reasoning about normative change, not evidence of an indefinitely self-revising, operational computational collective.

Source: Boella & van der Torre (2004), [Regulative and Constitutive Norms in Normative Multiagent Systems](https://cdn.aaai.org/KR/2004/KR04-028.pdf).

### 2. Virtual organizations already model distributed institutional authority

Boella, Hulstijn, and van der Torre (2005) model virtual organizations as normative multiagent systems. Their framework distinguishes local and global authorities, local and global enforcement, and multiple normative systems interacting at different levels.

Agents can change a virtual organization when they occupy roles with the relevant powers. The paper explicitly considers legislative, enforcement, and adjudicative roles, and describes agents changing rules through institutionally recognized acts.

Crucially, the authors say that the net behaviour of a normative system is determined by agents playing predefined roles governed by further norms. Their model is a prescriptive conceptual model, not an empirical demonstration of deployed autonomous organizations.

This makes the remaining dependency visible: organizational change is possible, but the authority and roles through which change occurs are represented within an existing normative structure.

Source: Boella, Hulstijn & van der Torre (2005), [Virtual Organizations as Normative Multiagent Systems](https://doi.org/10.1109/HICSS.2005.677).

### 3. A 2026 model explicitly specifies regulation adaptation

Yan et al. (2026), first published online on 25 August 2026, propose a general regulation adaptation model for multi-agent systems. It separates adaptation into three capabilities:

- **Detect:** identify regulations that may need to change.
- **Design:** construct changes, including creating, modifying, or removing regulations.
- **Execute:** apply the changes.

The model uses constitutive norms to generate adaptation facts and regulative norms to govern the agents that carry out adaptation. It is illustrated through extensions to normative engines and an agent architecture.

This is especially relevant because it connects rule change to a process that is itself governed by rules. The paper also states that the decision functions for detect, design, and execute are domain-dependent and outside its scope. Its future work includes completing the implementation and validating the model in organizational and hybrid settings.

The paper therefore provides a concrete model for regulation adaptation, but does not demonstrate that the adaptation process can autonomously revise all of its own decision criteria, authority relations, and constitutive mechanisms.

Source: Yan et al. (2026), [A Regulation Adaptation Model for Multi-Agent Systems](https://doi.org/10.3233/FAIA251245).

## What has been ruled out

The following are not defensible novelty claims:

- A collective can change its own rules.
- Agents can hold powers to create, modify, or remove norms.
- Constitutive rules can define institutional roles and authority.
- Multiple normative systems can interact across local and global levels.
- Regulation adaptation can be decomposed into detection, design, and execution.
- The regulation adaptation process can itself be governed by norms.

All of these have direct precedents in the literature cited above.

## The remaining uncertainty

The models examined do not establish a general solution to the following combined problem:

A computational collective changes its membership, objectives, constitutive rules, institutional roles, adaptation procedures, and assurance mechanisms. Some of the agents or mechanisms responsible for proposing, authorizing, evaluating, and enforcing changes may themselves be replaced or reorganized.

The open issue is not simply whether these elements can change. It is how their dependencies are represented and maintained when several of them change together.

Questions for further investigation:

1. **Authority regress:** If rules authorize agents to change rules, what happens when the rules defining those agents' authority are themselves challenged?
2. **Decision-function dependence:** If an adaptation model leaves its detect, design, and execute decision functions domain-dependent, what happens when those functions need to change?
3. **Constitutional conflict:** How are competing claims to authority resolved when different constituents recognize different rule systems?
4. **Continuity under institutional change:** What persists when the roles and procedures that define the collective are replaced?
5. **Assurance under revision:** How can a change be evaluated when the evaluator, its criteria, or its authority are part of the change?
6. **Empirical adequacy:** Which formal models have been implemented and tested in running systems, rather than only proposed as conceptual or logical frameworks?

These are questions, not findings that the literature has failed to answer.

## Current branch assessment

The broad idea of a self-governing computational collective is not new. Normative multiagent systems and virtual-organization research already contain much of its conceptual machinery.

The possible research opportunity, if one survives further investigation, lies in the interaction between institutional change, changing authority, changing evaluators, and continuity under concurrent structural transformation. It is not yet clear whether this is a distinct research problem or a combination of existing problems.

Keep this branch exploratory. Do not claim novelty, create a design, or change the main research direction on the basis of this evidence alone.


### 4. Normative change has its own formal theory—and trade-offs

Boella, Pigozzi, and van der Torre (2009) develop a framework for normative system change by adapting ideas from AGM belief revision to rule-based norms. They study expansion, contraction, and revision: adding norms, removing norms, and changing a normative system in response to potentially conflicting norms.

The paper identifies a significant formal difficulty: some familiar AGM postulates cannot be expressed for their norm representation, while other properties are consistent only under some input/output logics and not others. It also notes that adding or revising norms can make a normative system increasingly complex, creating a need to identify and remove redundancy.

This gives us a more exact result than the broad idea of recursive governance: even the formal semantics of changing a rule system involve trade-offs. A change operation cannot simply be assumed to preserve every desirable property.

Scope matters. The paper's abstract model focuses on regulative norms and formal properties of norm change. It does not solve the wider operational problem of a collective changing the institutions, roles, authorities, adaptation procedures, and assurance mechanisms responsible for governing those changes.

Source: Boella, Pigozzi & van der Torre (2009), [Normative Framework for Normative System Change](https://doi.org/10.1145/1558013.1558036).

## Updated assessment after formal norm-change work

We now have evidence for all of the following as established topics:
- institutional rules that define roles and powers;
- rules that specify who may modify a normative system;
- distributed and nested normative authorities;
- formal operations for expanding, contracting, and revising norm sets;
- runtime detection, design, and execution of regulation changes;
- constitutive and regulative norms governing the adaptation process itself.

The unresolved issue must therefore be stated more carefully than "who changes the rules?" Existing models already answer that in several ways.

A narrower possible issue is the **dependency structure of change**: when the rules, roles, agents, and mechanisms that authorize and evaluate changes are themselves being revised, what guarantees—if any—make the sequence coherent, non-contradictory, and continuous?

The literature examined so far does not establish that this is a new or unsolved problem. It does establish that change properties are logic-dependent and that the authority to change rules is itself represented through further institutional rules.

This is enough to justify a focused comparison of formal change models, but not enough to justify a new architecture or a novelty claim.


## Further examination: what remains stable during reconfiguration?

The next comparison moved from normative governance to distributed state-machine reconfiguration. This is useful because it makes continuity requirements concrete: a collective changes membership or topology while trying to preserve properties such as agreement, state consistency, and progress.

### 1. Reconfiguration is already a formal operation on distributed systems

Lamport, Malkhi, and Zhou (2010) define reconfiguration as changing the set of processes executing a distributed system. They show that reconfiguration can be represented as commands in the state machine itself, rather than requiring the system to stop and restart around an externally chosen configuration.

However, the paper explicitly separates the interface for reconfiguration from the decision of when to reconfigure and what new configuration to use. Those decisions may be made by any algorithm or a human operator. It also identifies the need to transfer information from old processes to new ones and distinguishes safety from liveness.

This is a useful boundary: a system may execute reconfiguration internally without autonomously determining the goals, criteria, or authority for reconfiguration.

Source: Lamport, Malkhi & Zhou (2010), [Reconfiguring a State Machine](https://www.cs.cornell.edu/courses/cs5414/2017fa/papers/Lamport10Reconfiguring.pdf).

### 2. Membership changes require overlap or a carefully defined transition

Raft's joint-consensus method avoids a direct switch from an old cluster configuration to a new one. During the transition, decisions require majorities from both configurations. This prevents old and new configurations from independently making conflicting decisions while different servers learn the change at different times.

The mechanism preserves a particular safety property under the Raft protocol's assumptions. It does not prove that arbitrary changes to the consensus protocol, its safety definition, or its trust assumptions would preserve that property.

Source: Ongaro (2014), [In Search of an Understandable Consensus Algorithm](https://ying-zhang.cn/dist/2014-raft.html), section 6.

### 3. Reconfiguration itself is difficult to verify

The Adore work (Honore et al., PLDI 2022) points out that many formal verification approaches for distributed protocols avoid the complexity of reconfiguration. It develops an abstract model that represents dependencies between committed and uncommitted states and election-quorum metadata, then uses it to mechanize a safety proof for a reconfigurable consensus protocol.

This demonstrates that reconfiguration is not merely an administrative change. It interacts with the protocol's core invariants and can invalidate them if handled incorrectly.

Source: Honore et al. (2022), [Adore: Atomic Distributed Objects with Certified Reconfiguration](https://flint.cs.yale.edu/flint/publications/adore.html).

### 4. Split and merge are now addressed directly

Xiong et al. (2025), in *ReCraft*, propose a Raft-based protocol supporting cluster split, merge, and multi-node membership changes without an external coordinator. They provide safety and liveness proofs under Raft's assumptions and implement the protocol in etcd.

This is an important counterexample to the idea that a collective cannot reorganize its own topology without a permanent external coordinator. The protocol can make split and merge decisions through consensus among participating nodes.

But its scope is still precise: it reorganizes cluster instances and membership while preserving the state-machine safety properties of the underlying protocol. It does not revise the meaning of consensus, the proof assumptions, or the criteria by which the protocol itself is judged.

Source: Xiong et al. (2025), [ReCraft: Self-Contained Split, Merge, and Membership Change of Raft Protocol](https://arxiv.org/abs/2504.14802).

## A crucial correction to the branch's framing

The phrase "no single authority remains permanently authoritative" is too broad to identify a research gap. Distributed protocols already support leadership changes, distributed voting, and reconfiguration without a permanently fixed leader or external coordinator.

The more exact distinction is between:

- **Configuration change:** changing which processes participate or how they are connected.
- **Protocol-governed reconfiguration:** changing configuration through a protocol whose safety conditions are specified.
- **Protocol change:** changing the mechanism that defines agreement, membership transitions, or safety.
- **Assurance change:** changing the proof obligations, models, assumptions, or evaluators used to justify the protocol.
- **Constitutional change:** changing the rules that define who may authorize any of the above.

The sources establish strong results for the first two and meaningful formal work on constitutional change in normative systems. They do not, by themselves, establish a general method for changing all these layers together while preserving the validity of the assurance argument.

## What is actually fixed in the examples?

| Work | What changes | What remains specified or assumed |
|---|---|---|
| Normative multiagent systems (Boella & van der Torre, 2004) | Norms and institutional categories | Formal language, rule semantics, modeled roles and game structure |
| State-machine reconfiguration (Lamport et al., 2010) | Processes executing the state machine | State-machine specification and correctness requirements |
| Raft joint consensus | Cluster membership and quorum configuration | Raft protocol and its safety/liveness assumptions |
| Adore (2022) | Distributed protocol configuration | Formal model and proof target |
| ReCraft (2025) | Membership, cluster split and merge | Raft assumptions and state-machine safety properties |

This table should not be read as a criticism of those papers. A formal model must specify its scope. The point is to identify the boundary of each result, not to demand that every paper solve every problem.

## Current best formulation of the open lead

> How can a computational organization change not only its membership and configuration, but also the protocols and institutional rules that authorize those changes, while maintaining a valid account of the properties it claims to preserve?

This is more precise than the earlier formulations, but it may still decompose into known problems in formal refinement, protocol upgrades, proof-carrying code, runtime verification, and institutional change.

The next investigation should compare those fields directly. In particular, examine whether a new protocol can be introduced and justified by the old protocol, whether assurance can survive changes to its own assumptions, and what happens when no common evaluator or transition authority is trusted by both old and new arrangements.

No novelty claim is justified yet.


---

## Protocol evolution, refinement, and the trust boundary

### Question

What justifies replacing a protocol or assurance mechanism while claiming that the resulting organization remains safe and continuous?

This examination separates three problems that are often collapsed:

1. **Artifact correctness:** does the new implementation satisfy its specification?
2. **Transition correctness:** can old and new versions coexist, exchange state, and move between operating modes without violating required properties?
3. **Specification and assurance continuity:** does the specification still express the properties that matter, and is the mechanism accepting the new proof still trustworthy?

A proof for the first problem does not automatically solve the second or third.

### Refinement is a real, established tool—not a general permission to change

Protocol refinement gives a formal relation between a more concrete protocol and an abstract one. The relation can support substitutability: the refined protocol may be used without losing properties established at the abstract level. The exact guarantees depend on the refinement definition and semantic model.

Christie, Chopra, and Singh (AAMAS 2020), *Refinement for Multiagent Protocols*, explicitly seek a refinement notion that preserves both safety and liveness while avoiding unnecessary restrictions on protocols and infrastructures. This is useful precedent for decentralized organizations, but it does not establish that arbitrary changes to a protocol's specification or proof system can be justified by refinement.

Source: https://www.ifaamas.org/Proceedings/aamas2020/pdfs/p258.pdf

Hoang et al. (2016), *Foundations for using linear temporal logic in Event-B refinement*, develop conditions for mapping temporal properties through refinement chains, including liveness under stated conditions. This matters because preserving state invariants alone is not equivalent to preserving temporal guarantees such as eventual progress.

Source: https://doi.org/10.1007/s00165-016-0376-0

Qiu et al. (2024), *LiDO: Linearizable Byzantine Distributed Objects with Refinement-Based Liveness Proofs*, show how a model that includes a pacemaker state can express liveness requirements for Byzantine consensus protocols as safety properties amenable to refinement proofs. They mechanize proofs for Jolteon in Coq. This is a specific technical construction, not a universal conversion of liveness into safety.

Source: https://doi.org/10.1145/3656423

**Finding:** refinement can justify implementation and protocol changes relative to a defined abstract model. It does not, by itself, decide whether that abstract model remains the right one, whether its property definitions should change, or who has authority to change them.

### The transition can be less safe than either endpoint

Online rolling upgrades create mixed-version states. Dumitraș, Narasimhan, and Tilevich (Onward! 2010), *To Upgrade or Not to Upgrade: Impact of Online Upgrades across Multiple Administrative Domains*, show that interactions between versions can create races and runtime states that conform to neither version's specification. Their analysis is particularly relevant when participants span administrative domains and cannot all be upgraded or coordinated by one operator.

Source: https://people.cs.vt.edu/tilevich/papers/UpgradeOrNot.pdf

Ajmani, Liskov, and Shrira's work on automatic distributed-system upgrades studies interoperability across versions, preservation of system state, and scheduling upgrades to limit disruption.

Source: https://dspace.mit.edu/entities/publication/d45c7ff6-1c56-4dee-9d59-3fb56d82a939

Kubernetes provides a deployed example of explicit transition constraints:
- supported version skew between control-plane and worker components;
- a specified component upgrade order;
- versioned APIs and deprecation periods;
- round-trip conversion requirements intended to avoid loss of persisted information;
- rollback constraints around storage-version changes.

Sources:
- https://kubernetes.io/releases/version-skew-policy/
- https://kubernetes.io/docs/reference/deprecation-policy/
- https://kubernetes.io/docs/concepts/overview/kubernetes-api/

**Finding:** a safe upgrade is not simply “verify new version, then install it.” It requires a model of the transition states, compatibility relations, state migration, and rollback or recovery conditions. Endpoint correctness does not imply transition correctness.

### Proof-carrying code moves trust; it does not abolish it

Proof-carrying code (PCC) lets a producer supply code together with a machine-checkable proof that it satisfies a consumer's stated safety policy. The consumer checks the proof before execution. Foundational PCC work sought to reduce the trusted computing base by grounding proofs in a small, carefully specified logic and checker.

Andrew Appel's Princeton FPCC project documents the central recursive question: if a checker accepts a proof, why trust the checker? The project addressed this by building a small proof checker and machine-checking the soundness argument for the larger system.

Source: https://www.cs.princeton.edu/~appel/fpcc.html

Wu, Appel, and Stump, *Foundational Proof Checkers with Small Witnesses*, discuss the twin challenges of proof size and trustworthy proof rules.

Source: https://www.cs.princeton.edu/~appel/papers/checker.pdf

Lean's current documentation makes the architecture explicit: tactics and elaboration produce proof objects, while a small kernel or independent checker validates them. The theorem-proving interface need not itself be trusted in the same way as the checker. Lean also notes that when verified code is compiled and executed, the trusted base expands to include the compiler, runtime, backend, and linked external code.

Source: https://lean-lang.org/faq/

This yields an important distinction:

- **Proof producer:** can be large, complex, extensible, and potentially untrusted.
- **Proof object:** evidence presented for checking.
- **Proof checker/kernel:** the mechanism whose soundness is relied upon.
- **Specification and assumptions:** the formal statement that the proof actually establishes.
- **Connection to deployed artifact:** the argument that the checked object corresponds to the code/protocol that will run.

A proof can be valid relative to a formal specification while the specification omits an important real-world condition. A checker can correctly validate a proof about the wrong artifact. A sound checker cannot make a false specification true.

**Finding:** proof-carrying code is a way to make acceptance depend on checkable evidence rather than trust in the producer. It does not eliminate the need to justify the checker, specification, assumptions, and artifact correspondence.

### Does the checker have to be immutable?

The examined sources support small trusted kernels and independent checking as practical trust-reduction strategies. They do not establish a theorem that every evolving system must retain one permanently immutable checker.

Several possibilities need to be distinguished:

1. **Stable checker, changing producers:** proof-generation tools and protocol implementations evolve while the checker remains fixed.
2. **Overlapping checkers:** old and new checkers both validate a transition artifact or proof during a migration.
3. **Cross-checking:** independently implemented checkers evaluate the same proof object.
4. **Checker replacement with a refinement argument:** a new checker is justified against a formal specification of the old checker's accepted judgments.
5. **External anchoring:** an evaluator outside the changing organization validates the transition.
6. **Re-bootstrap:** a new trust base is established through a separately justified process.

These are candidate patterns, not interchangeable guarantees. Independent implementations reduce some common-mode risks but do not prove independence. An overlap period can preserve continuity only if the overlap itself is correctly specified and the old checker remains trustworthy for the relevant claims. A refinement proof for a new checker still depends on the logic and checker used to validate that proof.

CakeML offers a concrete example of extensive verification and bootstrapping: its project reports a bootstrapped compiler and verified applications. This demonstrates that substantial parts of a toolchain can be verified and bootstrapped; it does not mean the entire physical and software trust chain has no assumptions.

Source: https://cakeml.org/

### A distinction that now appears necessary

The research should keep these claims separate:

- **Property preservation:** the same formally stated property remains true after a change.
- **Specification preservation:** the meaning and interpretation of that property remain stable.
- **Assurance preservation:** the evidence and checking process still justify the claim.
- **Authority continuity:** there is a justified account of who or what may accept a changed specification, checker, or proof standard.

These are analytically distinct. For example, a new protocol may preserve linearizability relative to an unchanged model, while a simultaneous change to the model's definition of an operation changes what the claim means. A mathematically valid proof can remain valid even if an institution changes which proofs it accepts; conversely, institutional acceptance cannot make an invalid proof valid.

The last distinction is an analytical separation, not yet a complete formal theory.

### What is established, and what is not

Established by the examined literature and systems:

- Formal refinement can preserve specified safety and, under suitable frameworks and assumptions, liveness properties.
- Online upgrades can create unsafe mixed-version states even where each endpoint version is considered correct.
- Version skew, compatibility, migration, and upgrade order can be explicitly constrained in deployed systems.
- Proof-carrying code can shift trust from a code producer to a machine-checkable proof and a comparatively small checker.
- Small kernels and independent proof checkers are practical techniques for reducing the trusted computing base.

Not established:

- A general method for changing a protocol, its specification, and its assurance mechanism together while preserving a justified continuity claim.
- That one immutable checker is logically necessary in every such system.
- That multiple checkers are genuinely independent merely because they are separately implemented.
- That formal proof of a model guarantees that the deployed system satisfies the model's assumptions.
- That an internally governed organization can revise the criteria by which its own revisions are accepted without relying on some further trust relation.

### Revised research question

> Under what conditions can a computational organization replace its protocols and assurance mechanisms while preserving not only specified properties, but also a justified relationship between those properties, the evidence for them, and the mechanisms authorized to accept that evidence?

This is narrower than asking whether a system can change everything about itself. It exposes several potentially independent research problems: protocol refinement, transition verification, specification evolution, checker replacement, and legitimacy of assurance acceptance.

### Next examination

The next useful step is not to invent a new architecture. It is to look for existing formal work on:
- refinement of specifications themselves, not only implementations;
- verified replacement or evolution of proof checkers and kernels;
- proof-carrying upgrades and state migration;
- assume-guarantee reasoning when old and new components are developed under different assumptions;
- formal treatment of who may revise a specification or assurance policy.

Do not call this a novel gap until those bodies of work have been examined.



---

## Reasons, causes, and justification in autonomous agents

### Why examine this distinction?

A recent discussion raised a distinction between acting for a reason, being prompted or caused to act, and being justified in acting. This is not a new distinction invented for this project. It is a long-standing problem in the philosophy of action, and it has already begun to enter work on explainable AI and normative autonomous agents.

The relevance to this research is specific: a computational organization may need to explain why an agent acted without treating that explanation as proof that the action was acceptable.

### Established distinctions in philosophy of action

The Stanford Encyclopedia of Philosophy's 2024 revision of *Reasons for Action: Justification, Motivation, Explanation* distinguishes:

- **Normative reasons:** considerations that count in favour of an action.
- **Motivating reasons:** considerations in light of which the agent acts.
- **Explanatory reasons:** facts that explain why the action occurred, which need not be either motivating or justifying reasons.

The same consideration can occupy more than one role, but the roles are not interchangeable. An agent can act for a reason that does not actually favour the action. Conversely, a good reason can exist without motivating the agent.

Source: https://plato.stanford.edu/entries/reasons-just-vs-expl/

The distinction is contested in its details. It should not be treated as a settled psychological model or transferred directly to software agents as though software had human intentions.

### Existing computational work

This is not absent from AI research.

1. **Normative practical reasoning for software agents.**  
   Work on practical reasoning with norms formalizes the tension between an agent's goals and the norms that constrain or guide its actions. One model compares plans using goal utility and the costs of norm violations. This shows that autonomous-agent research already distinguishes goal pursuit from normative constraint, although the formalization is not equivalent to a complete theory of human motivation or moral justification.

   Source: https://doi.org/10.1016/j.engappai.2017.07.021

2. **Norm adoption and compliance.**  
   Morris-Martin, De Vos, and Padget's review of norm emergence discusses why agents comply with or adopt norms, including expected benefit, punishment avoidance, and cooperative motivations. It also distinguishes regimented systems, where prohibited actions are unavailable, from systems in which agents retain freedom to violate norms.

   Source: https://doi.org/10.1007/s10458-019-09422-0

3. **Reason-giving explainable AI.**  
   Recent work explicitly imports the distinction between motivating and normative reasons into decision-support systems. It argues that explanations should not simply present reasons that would justify a recommendation; they should also identify the considerations that actually motivated the system's recommendation, because the system may have made a mistake.

   Source: https://doi.org/10.1007/s13347-022-00510-w

4. **Justificatory explanations in machine learning.**  
   Research on justificatory explanations argues that a description of how an output was produced is not enough. An adequate justification must also supply reasons that count in favour of the decision, rather than merely a plausible causal account.

   Source: https://doi.org/10.1007/s00146-022-01389-z

5. **The limits of feature-based explanation.**  
   Counterfactual explanation research distinguishes inputs that causally change a model's decision from feature-importance scores that merely correlate with or influence a prediction. Even a faithful causal explanation of a decision does not by itself establish that the decision was justified.

   Source: https://arxiv.org/abs/2001.07417

### A useful analytical separation

For a computational action, at least four questions may need separate answers:

1. **What happened?** What action was executed, by which component, and with what effects?
2. **What produced it?** Which inputs, state, rules, model outputs, or environmental events causally contributed?
3. **What did the decision process treat as a reason?** Which goals, beliefs, preferences, constraints, or retrieved considerations actually guided the choice?
4. **What justified the action?** Which applicable obligations, permissions, evidence, interests, or other normative considerations count in favour of it?

The fourth question may require information not present in the agent's own decision trace. A system's self-report of its reasons is evidence about its account of the decision, not conclusive proof of the causal process or the action's justification.

### Important caution: intention and justification

An action's lack of malicious intent does not establish that it was justified. Nor does an undesirable outcome establish that the original decision was malicious or irrational. Intention, available evidence, foreseeable consequences, authority, and applicable obligations are distinct dimensions of assessment.

This does not settle questions of moral responsibility. It prevents one dimension from silently standing in for the others.

### Relevance to the broader research

The distinction may matter when an evolving computational organization:
- reconstructs why a previous action was taken;
- audits whether an action followed its operative goals or instructions;
- evaluates whether an agent's reasons were supported by available evidence;
- distinguishes an explanation from a defence;
- revises a decision policy after discovering that its former reasoning was inadequate.

There is a potential connection to the earlier assurance problem: a system may preserve a complete causal trace and still lack a justification for the action. Conversely, a decision may be justified by reasons that were not the actual causes of the agent's choice.

This is an analytical connection, not yet a demonstrated unified theory.

### What remains open

- Can software agents meaningfully possess motivating reasons, or should the term be reserved for human/mental agency while software is described in terms of operative representations and decision variables?
- How can a system distinguish a faithful account of its actual decision process from a post-hoc rationalization?
- Can normative justification be evaluated independently of the agent that produced the action?
- How should conflicts among goals, permissions, obligations, and consequences be represented without collapsing them into one utility score?
- What evidence is needed to attribute a decision to a particular agent, model, policy, or organizational process?
- When an agent's decision process changes, how can its historical reasons be reconstructed without projecting the new policy backwards?

### Current assessment

The basic distinction is established in philosophy and already has computational counterparts in normative agent reasoning and explainable AI. It is not a novel discovery for this project.

The potentially useful research question is narrower:

> How can a computational organization preserve and assess the distinction between the causes of an agent's action, the considerations that guided its decision, and the reasons that justify accepting the action—especially when the agent's decision process and governing norms can change?

No claim is made that software agents have human-like intentions, that a decision trace reveals all causes, or that a formal normative model settles moral justification.


### Temporal evaluation: when later rules judge earlier actions

A further complication must be accounted for within the existing question about reasons, justification, and changing norms. It is not a new research direction.

An agent may have acted under the rules then in force. After the organization changes its rules, it may assess the same action differently. This requires separating at least three temporal questions:

1. **What norm governed the action when it occurred?**
2. **What does the organization currently think about the action, using its present norms and knowledge?**
3. **Does the later assessment claim that the old norm was changed, or that the old norm was misunderstood and the action was already impermissible?**

These are not equivalent. A later rule can make an action unacceptable going forward without necessarily making the earlier action a violation at the time. But new evidence or a changed interpretation may also lead an organization to conclude that an earlier action violated a rule that was already applicable.

#### Existing computational precedent

Huang et al. (IJCAI 2016), *Normative Multiagent Systems: The Dynamic Generalization*, explicitly model normative systems whose applicable norms can vary with system state and circumstances. The paper identifies static normative systems as too restrictive for settings in which norms differ across conditions, and studies norm synthesis and norm recognition in a dynamic model.

Source: https://ijcai.org/proceedings/2016/163

Dell'Anna et al. (IJCAI 2023), *Data-Driven Revision of Conditional Norms in Multi-Agent Systems*, use execution traces to synthesize and revise conditional prohibitions when objectives and operating contexts change. Their evaluation uses an urban-traffic simulator. This demonstrates that execution history can be used to revise norms; it does not by itself settle how historical actions should be judged under old versus new norms.

Source: https://www.ijcai.org/proceedings/2023/773

The legal doctrine of intertemporal law offers a useful comparison, but not a ready-made computational solution. Wheatley (2021), *Revisiting the Doctrine of Intertemporal Law*, examines the tension between assessing an act under the law contemporary with it and accounting for changes in law over time. The doctrine distinguishes the temporal applicability of norms from the question of how later evidence may affect what can be known about the law that applied at an earlier date. The doctrine is contested in its details and must not be imported wholesale into software governance.

Source: https://doi.org/10.1093/ojls/gqaa058

#### Consequence for a computational record

A system that wants to make reliable historical assessments may need to preserve:
- the action and its timestamp;
- the norm set and version that the system treated as applicable at that time;
- the relevant facts and evidence available to the decision process;
- the agent's recorded decision rationale;
- later norm revisions and their effective dates;
- any later reinterpretation of the earlier norm, with its supporting evidence and provenance.

The record should not silently overwrite the old norm or the old assessment. It should be possible to say both: "this action complied with the rule as then represented and applied" and "under the current standard, we now regard this action as unacceptable." If the later conclusion is that the old rule was already different from what the system believed, that is a separate retrospective finding and should be recorded as such.

This is a candidate audit requirement inferred from the temporal problem, not a claim that the cited papers prescribe this exact data model.

#### What remains unresolved

- When should a norm change apply only prospectively, and when may it legitimately affect ongoing processes or past cases?
- How should a system distinguish a genuinely new norm from a corrected interpretation of an older norm?
- Can an agent's historical decision be fairly assessed when it lacked information that became available only later?
- How should the organization record disagreement between the historical decision-maker and a later evaluator?
- Which aspects of a historical judgment should be immutable (the record of what was known and applied), and which may be revised (the organization's present interpretation)?

This temporal distinction belongs inside the current investigation of norm evolution and justification. It does not establish a separate project thesis.


---

## Temporal evaluation of evolving normative systems

### Research question

How can an organization evaluate a past action under the rules that applied at the time, under its current rules, and under a later-corrected account of what the earlier rules actually meant—without conflating these evaluations?

This is a continuation of the existing examination of norm evolution and justification.

### Normative Temporal Logic: obligations indexed by normative system

Ågotnes, van der Hoek, Rodríguez-Aguilar, Sierra, and Wooldridge (IJCAI 2007), *On the Logic of Normative Systems*, introduce Normative Temporal Logic (NTL). It generalizes branching-time temporal logic CTL by indexing deontic operators to a normative system. An obligation or permission is therefore evaluated in the context of a particular normative system, with temporal operators describing how it holds over paths.

The paper gives a sound and complete axiomatization and analyzes model-checking complexity. It establishes that formal temporal reasoning can be explicitly contextualized to normative systems rather than treating norms as timeless, context-free propositions.

Source: https://ijcai.org/proceedings/2007/190

Scope caution: NTL provides a logic for reasoning about temporal obligations in a normative-system context. It does not, by itself, provide a full account of historical recordkeeping, later reinterpretation, or the provenance of changes to the normative system.

### Legal dynamics: two temporal dimensions for a norm

Tamargo, Martinez, Rotolo, and Governatori (2021), *Time, Defeasible Logic and Belief Revision: Pathways to Legal Dynamics*, develop a temporalized defeasible logic for changing legal systems.

A central distinction is between:

1. **Time of force:** when a norm is in force in the normative system.
2. **Viewpoint/version time:** the version of the normative system from which the norm is being considered.

Their formalism introduces temporalized rules with a viewpoint and meta-rules that can describe conditions for modifying other rules. A legal system is represented as a sequence of versions, each containing a repository of norms. This makes it possible to ask about a rule's content at a time within a particular version of the system.

The authors explicitly describe using a current version of a legal system to reason as if it had been revised in the past, and model retroactive legal modifications. They distinguish transient and persistent effects of rules across later versions.

Source: https://openportal.isti.cnr.it/data/2021/460460/2021_460460.published.pdf

This is a particularly close formal precedent for the problem under examination. It demonstrates that the distinction between when a rule applies and which version of the normative system is used to evaluate it is not merely an informal audit convention; it can be represented in a formal logic.

Scope caution: the paper addresses legal normative theories using defeasible logic. It does not establish that its exact semantics should be adopted by autonomous computational organizations, nor that all real-world reasons for retrospective evaluation can be reduced to its formal model.

### Temporal databases: two times may still be insufficient

Bitemporal databases distinguish:

- **Valid time:** when a fact is considered true in the modeled domain.
- **Transaction/system time:** when the database recorded or believed that fact.

This supports two different historical questions: what is now believed to have been true at a past time, and what the database believed at that past time.

XTDB documents both timelines and supports queries that include or exclude subsequent corrections. Its example shows how an organization can preserve the original recorded view while also representing a corrected effective timeline.

Source: https://docs.xtdb.com/about/time-in-xtdb.html

However, temporal-database research has identified cases where valid time and transaction time alone do not fully preserve historical states. J. F. Roddick and colleagues' 1994 paper, *Resolution of Time Concepts in Temporal Databases*, argues that event time is also needed to model retroactive and proactive updates, error corrections, and delayed updates without loss of information.

Source: https://doi.org/10.1016/0020-0255(94)90059-0

This is a warning against prematurely assuming that a two-column or two-axis temporal model captures all relevant history. For normative systems, a further version/viewpoint dimension may also be needed, as the legal-dynamics work demonstrates.

### A three-question evaluation, not one mutable verdict

The combined literature suggests that an action record may need to support distinct queries:

1. **Contemporaneous evaluation:** Given the normative-system version and evidence available to the decision-maker at the time, was the action permitted, required, or prohibited?
2. **Current retrospective evaluation:** Under the organization's current normative-system version, how is that past action now classified?
3. **Corrected historical evaluation:** Given what the organization now believes about the earlier rule's content or applicability, what should the historical evaluation have been?

The third question must not be silently substituted for the first. A later rule may change the standard prospectively; a later correction may instead claim that the earlier record or interpretation was wrong; and a later normative revision may explicitly have retroactive effect. Those are different kinds of change.

A minimally adequate history for this purpose may need to retain:
- action/event time;
- time the action and its evidence entered the record;
- the norm's effective interval;
- the normative-system version from which the norm was evaluated;
- the rule's provenance and the authority/process that introduced or revised it;
- the evidence and interpretation available to the original decision process;
- later corrections, reinterpretations, and their effective scope.

This is a derived analytical checklist, not a schema prescribed by the cited works.

### What this examination establishes

- Temporal logic already supports obligations and permissions indexed to normative systems.
- Formal work on legal dynamics distinguishes a norm's time of force from the version/viewpoint of the normative system in which it is evaluated.
- That formalism can represent retroactive legal modifications and reasoning from a current version about earlier legal states.
- Bitemporal databases preserve both when a fact is valid and when it was recorded/known.
- Temporal-database research shows that event time may be a further necessary dimension for preserving histories involving retroactive changes, delayed updates, and corrections.

### What remains unresolved for computational organizations

- How should the organization distinguish a new rule from a corrected account of an old rule?
- What authorizes a rule revision to apply retroactively, and how is that scope represented?
- How should a past action be assessed when its actor lacked evidence that became available later?
- Can the action record preserve the original decision process without treating the agent's self-reported rationale as conclusive?
- How can a current normative system disagree with a historical assessment without rewriting the historical facts?
- How should incompatible evaluations from different normative versions be represented and communicated?
- What temporal model is sufficient when action time, knowledge time, norm effective time, and normative-version time all differ?

### Current assessment

The underlying temporal problem is not novel in isolation. Normative temporal logic, legal dynamics, and temporal databases each supply established pieces. The legal-dynamics formalism is especially close to the problem of evaluating past actions under changing rules.

The remaining question is whether these pieces can be composed into a useful and formally sound account for computational organizations whose agents, decision procedures, norms, and assurance mechanisms all evolve. No novelty claim is justified until that composition is compared with further work on provenance, accountability, and computational governance.


---

## Provenance, authorization, and accountability

### Research question

What can an organization establish about the origin and authorization of a rule change or action, and what remains unproven even when its history is recorded, signed, and tamper-evident?

This continues the investigation of norm evolution and historical evaluation. It does not introduce a new project thesis.

### W3C PROV: a common model for provenance

The W3C PROV family provides a domain-agnostic data model for describing the entities, activities, and agents involved in producing or influencing something.

Its core concepts include:
- **Entities:** documents, data, plans, software artifacts, rules, or other things with identifiable aspects.
- **Activities:** processes that use or generate entities over time.
- **Agents:** people, software, or organizations that bear some responsibility for activities or generated entities.
- **Relations:** usage, generation, derivation, association, attribution, communication, and delegation.

PROV can represent an agent acting on behalf of another agent, and can represent the provenance of plans and agents themselves. It also supports bundles: provenance descriptions can themselves have provenance.

Sources:
- https://www.w3.org/TR/prov-dm/
- https://www.w3.org/TR/prov-o/
- https://www.w3.org/TR/prov-primer/

The PROV model is deliberately generic. Its primer explicitly leaves roles application-specific. The model can describe that an agent was associated with an activity and that another agent delegated to it, but it does not define the legitimate authority of that delegation in a particular organization.

An important limitation appears in the PROV data model's treatment of derivation: the existence of a usage/generation chain alone is not sufficient to establish that one entity was genuinely derived from another. The relevant influence must also hold, and the means of determining it are outside the generic model.

**Finding:** provenance provides a shared vocabulary for describing where things came from and which agents participated. It does not, on its own, establish the truth of every provenance assertion, the completeness of the record, or the legitimacy of the authority represented.

### in-toto: authorization and evidence for a process

The in-toto framework applies provenance and cryptographic verification to software supply chains.

A project owner defines a signed layout that specifies:
- the steps expected in the supply chain;
- which functionaries are authorized to perform each step;
- the commands and artifact rules expected for steps;
- thresholds requiring evidence from multiple distinct functionaries.

Functionaries produce signed link metadata recording materials, products, commands, and other execution details. A client verifies the layout, signatures, authorized functionaries, thresholds, and whether reported materials and products satisfy the declared rules.

Sources:
- https://in-toto.io/docs/getting-started/
- https://in-toto.readthedocs.io/en/stable/model.html
- https://github.com/in-toto/specification/blob/master/in-toto-spec.md

This is more than a history of events: it binds a declared process and its authorization structure to signed evidence of execution.

But the framework has a defined trust model. The project owner defines the layout. The signatures establish that the layout and link metadata were signed by corresponding keys; they do not prove that the project owner's choice of process or authorized actors was substantively legitimate. Nor does a signature alone prove that a key was not compromised or that the recorded execution captures every relevant fact.

**Finding:** process provenance can be checked against an authorization policy. The authority and correctness of that policy remain separate questions.

### Certificate Transparency: tamper evidence and shared observation

RFC 9162 specifies Certificate Transparency version 2.0. A log stores entries in an append-only Merkle tree. Signed tree heads, inclusion proofs, and consistency proofs allow monitors and clients to check whether entries were included and whether a later tree is consistent with a previously observed tree.

Auditing includes checking:
- promised entries were incorporated within the required merge delay;
- the append-only property;
- consistency of the log view presented to different query sources.

Source: https://www.rfc-editor.org/rfc/rfc9162.html

However, append-only structure alone does not guarantee that all observers see the same history. A log can attempt to present different views to different observers (a split-world or equivocation attack). Gossip protocols and cross-observer comparison have therefore been studied as ways to detect inconsistent views.

Sources:
- https://datatracker.ietf.org/doc/html/rfc9162
- https://doi.org/10.1109/CNS48642.2020.9162197

**Finding:** cryptographic append-only logs can make alteration of an observed history detectable. They do not automatically guarantee complete submission, universal visibility, or agreement among observers. Those require additional assumptions and monitoring arrangements.

### SLSA: provenance quality has separate dimensions

The SLSA framework makes a particularly useful distinction between three dimensions of build provenance integrity:

- **Completeness:** what information is included?
- **Authenticity:** how strongly is the statement tied to the claimed builder?
- **Accuracy:** how resistant is provenance generation to tampering within the build process?

Higher build levels impose stronger requirements on the provenance generation process and its isolation from untrusted build steps. The specification also makes clear that the consumer must identify which build platform and related components it is trusting.

Sources:
- https://slsa.dev/spec/v1.1/requirements
- https://slsa.dev/spec/v1.1/provenance

SLSA is specific to software artifact production, so it should not be treated as a general accountability standard for every organizational decision. Its separation of completeness, authenticity, and accuracy is nevertheless useful.

A record can be:
- authentic but incomplete;
- complete as a statement but generated inaccurately;
- accurately generated but based on an untrusted source;
- cryptographically intact but insufficient to establish whether the action was justified.

**Finding:** provenance quality is not a single property. Authenticity, completeness, accuracy, and policy compliance must not be collapsed into a generic "verified" status.

### Five distinct questions an accountability claim may conceal

The examined standards suggest separating:

1. **Occurrence:** did the action or change actually happen?
2. **Attribution:** which person, software agent, organization, or delegated agent participated?
3. **Authorization:** was that actor authorized under the applicable policy at that time?
4. **Integrity and completeness:** has the evidence been altered, omitted, or shown inconsistently to different observers?
5. **Justification:** were there sufficient reasons to accept the action, given the evidence, applicable norms, and consequences?

These questions are related but no one answer entails all the others.

For example, a valid signature can establish that a key signed a statement. To attribute that signature to a particular actor requires a trustworthy key-identity binding. To establish authorization requires a policy and evidence that the authorization applied at the relevant time. To establish justification requires a further assessment of the action and its reasons.

### What happens when the authorization policy changes?

The previous research on temporal normative systems becomes relevant here.

A record that says "actor A was authorized" is incomplete unless the relevant authorization policy can be identified. If the policy changes later, an evaluator needs to know:
- which policy version applied at the time;
- when that version became effective;
- which authority or process approved it;
- whether the actor's authority was direct or delegated;
- whether the delegation itself was valid under the applicable policy;
- whether a later revision is prospective, retroactive, or a correction of the historical record.

This is not solved merely by signing the event. The authorization policy and its own provenance also need to be examined.

A possible recursive chain appears: the actor is authorized by a policy; the policy is approved by an authority; that authority is established by another policy or constitutional arrangement. This resembles the earlier question about changing assurance mechanisms. It should be investigated rather than assumed to require an ultimate permanent authority.

### What is established, and what is not

Established:
- W3C PROV supplies a generic model for entities, activities, agents, derivation, attribution, association, and delegation.
- in-toto binds an explicitly declared process and authorized functionaries to signed execution evidence and consumer-side verification.
- Certificate Transparency supplies cryptographic inclusion and consistency mechanisms for append-only logs.
- Split-view attacks show why independent observation and gossip can matter beyond a log's internal consistency proofs.
- SLSA separates provenance completeness, authenticity, and accuracy.

Not established:
- That any one provenance model provides a complete theory of accountability.
- That signed evidence proves the signer acted legitimately or that the action was justified.
- That an append-only log contains every relevant event.
- That a record's cryptographic integrity establishes the truth of the recorded claim.
- That a policy's signature proves the policy itself was legitimately adopted.
- That multiple observers, witnesses, or signers are independent merely because they have distinct identities.

### Revised analytical question

> What evidence is sufficient to establish not only that a computational action or rule change was recorded and attributed, but also that the actor was authorized under the historically applicable policy—and how can that authorization itself be traced and evaluated as policies evolve?

This is a synthesis question across provenance, secure logging, authorization, normative systems, and temporal evaluation. The individual components are established; whether their composition exposes a distinct research problem remains open.

### Next examination

The next step should investigate the recursive authorization problem directly:
- formal models of delegation and authority chains;
- revocation and expiration of delegated authority;
- capability security and object-capability systems;
- threshold authorization and quorum governance;
- policy versioning and historical authorization checks;
- accountability models that distinguish traceability from responsibility.

Do not assume that a chain ending in a root key or administrator is automatically legitimate. Equally, do not assume that distributed authorization eliminates the need for a trust basis. Examine the models and their limits.


---

## Distributed delegation, revocation, and the limits of authority chains

### Research question

Can authority be delegated and verified across multiple independent participants without a permanently central authorization server—and what happens when a delegation is revoked, disputed, or rooted in an authority that is no longer trusted?

### SPKI/SDSI: authorization as a verifiable chain

SPKI/SDSI takes a key-oriented approach to authorization. A verifier can accept a request when the requester presents a certificate chain showing that its public key belongs to a group authorized by the resource's access-control list, or that authority was delegated to it through one or more certificate steps.

Clarke et al. (2001), *Certificate Chain Discovery in SPKI/SDSI*, study how to find such chains efficiently and extend the method to threshold subjects, where multiple principals must co-sign an authorization request.

Sources:
- https://doi.org/10.3233/JCS-2001-9402
- https://people.csail.mit.edu/rivest/pubs/CEEFx01.pdf

SPKI certificates encode an issuer, subject, authorization, delegation flag, and validity. The delegation flag determines whether the recipient may further propagate the granted authority. The SPKI requirements document also discusses validity periods, certificate revocation lists, and online revalidation.

Source: https://www.rfc-editor.org/rfc/rfc2692.html

This is a concrete distributed trust model: authorization can be established through evidence presented to a verifier rather than through a single online central decision service for every request.

But the chain answers a bounded question: does this credential sequence satisfy the verifier's authorization rules? It does not independently establish that the initial key or group should be trusted, or that the initial policy was legitimate.

### RT: authority can be local, delegated, and constrained by roles

Li, Mitchell, and Winsborough (IEEE S&P 2002), *Design of a Role-based Trust-management Framework*, introduce RT, a family of languages for distributed authorization policies and credentials.

RT includes:
- localized authority over role definitions;
- delegation in role definition;
- linked and parameterized roles;
- manifold roles for threshold and separation-of-duty requirements;
- delegation of role activations.

The paper formalizes credential semantics through translation into Datalog rules and argues that the resulting reasoning is tractable.

Sources:
- https://doi.org/10.1109/SECPRI.2002.1004366
- https://crypto.stanford.edu/~ninghui/papers/rt_discex03.pdf

This is important because distributed authority need not mean every participant can authorize every action. A participant can control a local role or delegate a narrowly defined role, while policy composition determines whether a request satisfies the broader authorization requirements.

A threshold or separation-of-duty rule can prevent one principal from satisfying a policy alone. It does not, by itself, explain why the selected principals or threshold policy are legitimate.

### Macaroons: delegation can attenuate authority

Birgisson et al. (NDSS 2014), *Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud*, introduce bearer credentials built from chained message authentication codes. A holder can delegate a macaroon while adding caveats that restrict how, where, by whom, and for what purpose it can be used.

Source:
- https://research.google/pubs/macaroons-cookies-with-contextual-caveats-for-decentralized-authorization-in-the-cloud/
- https://www.ndss-symposium.org/ndss2014/ndss-2014-programme/macaroons-cookies-with-contextual-caveats-for-decentralized-authorization-cloud/

This provides a useful security property: delegation can narrow authority rather than simply copy the full permission set. A recipient cannot remove previously attached caveats without invalidating the chained authentication.

But attenuation is not the same as revocation. A credential that has been delegated may remain usable until it expires or until the service checks some revocation or contextual condition. Macaroons therefore do not eliminate the problem of invalidating already-issued authority.

### Capability systems: revocation is a distinct design problem

Object-capability systems commonly support:
- unforgeable references that confer authority;
- delegation by passing a capability;
- attenuation by producing a capability with fewer rights;
- revocation mechanisms that invalidate or interpose on delegated capabilities.

A capability derivation tree can make it possible to revoke descendants of a capability. However, this depends on the system retaining appropriate control or indirection over the derivation structure. Purely copied, independently usable bearer authority is harder to revoke instantly without some online check or key change.

Murray and Grove (2008), *Non-delegatable Authorities in Capability Systems*, show that non-delegatable authority can be represented in capability systems, addressing a case where one wants to grant permission without also granting the right to propagate that same authority.

Source: https://doi.org/10.3233/JCS-2008-0314

A more recent example, *Enabling Cloud-Scale Distributed Capabilities* (2025), proposes a sharded decentralized capability system with capability versioning and application-defined revocability, addressing scalability, performance, and fault-tolerance limitations in prior systems.

Source: https://doi.org/10.1145/3723851.3723854

This is evidence that distributed delegation and revocation remain active systems-engineering problems, not merely solved primitives. The 2025 proposal's results are specific to its design and evaluation; they do not establish a universal revocation mechanism.

### Revocation introduces a time and availability trade-off

A verifier must decide whether a credential remains valid. Several mechanisms are possible:

- **Short validity periods:** limit how long stale credentials can remain usable, but require renewal and depend on clocks and issuance availability.
- **Revocation lists:** publish credentials that are no longer valid, but verifiers need fresh and authentic list data.
- **Online status checks:** ask an authority or status service at use time, but reintroduce an availability and trust dependency.
- **Indirection:** capabilities refer through a revocation-controlled object or service, which can be disabled, but access then depends on that indirection.
- **Epochs or key rotation:** change a shared version/key so old credentials stop validating, but may invalidate more authority than intended and require coordinated distribution.
- **Distributed revocation state:** replicate revocation information, but now the system must define consistency, freshness, and behaviour during partitions.

RFC 2692 explicitly notes that revocation information itself needs a lifetime and validity interval; communication delay and clock skew make instantaneous, universally consistent status assumptions unrealistic.

Source: https://www.rfc-editor.org/rfc/rfc2692.html

The precise trade-off depends on the threat model and system. A system that accepts stale revocation information during a network partition may preserve availability while temporarily accepting authority that has been revoked elsewhere. A system that refuses all requests until it can obtain current revocation state may preserve a stricter authorization property while sacrificing availability.

This is not a claim that all revocation designs have one universal impossibility result. The relevant consistency and availability guarantees must be specified for the particular model.

### Threshold authorization distributes control, but does not settle legitimacy

SPKI/SDSI certificate-chain discovery supports threshold subjects. RT supports manifold roles for threshold and separation-of-duty policies. Threshold cryptography can also split signing capability among participants so that a quorum is needed to produce a valid signature.

For example, threshold-signature research formalizes schemes in which a threshold number of key shares are needed to sign, while security is intended to hold against a bounded number of corrupted participants.

Source: https://doi.org/10.1016/j.tcs.2016.02.031

These techniques distribute the ability to exercise an authority. They do not determine:
- who selected the participants;
- who selected the threshold;
- whether the threshold should be changed;
- how membership changes affect existing delegations;
- what happens if a quorum is unavailable;
- how a compromised or coercively controlled quorum is handled.

A quorum can be cryptographically valid and still make an illegitimate decision under the organization's own rules. Conversely, a legitimate decision may fail to obtain a signature if enough participants are unavailable.

### The trust root is not eliminated by distributing authorization

The examined models distribute parts of the authorization process, but they do not make trust disappear.

A verifier still needs some initial policy, key, group, role, capability, or trust-management rule against which a presented delegation chain is evaluated. The initial authority can be local, distributed, threshold-controlled, or established through a bootstrap procedure. Those are different trust architectures, not an absence of trust assumptions.

The question "who authorized the first authority?" can therefore be misleading if it assumes every authorization must itself be authorized by an earlier certificate of the same type. Some systems define a resource owner, local policy, initial key, or bootstrap configuration as a starting assumption. The important research task is to make that assumption explicit and examine how it can be changed or contested.

A chain of certificates proves a chain of cryptographic delegations relative to a trust anchor. It does not prove that the trust anchor deserves trust in an unrestricted moral, political, or institutional sense.

### What is established, and what is not

Established:
- SPKI/SDSI supports chained delegation and certificate-chain authorization.
- RT supports decentralized role definitions, local authority, role delegation, threshold roles, and separation-of-duty policies.
- Macaroons support decentralized delegation with cryptographically enforced attenuation and contextual caveats.
- Capability systems support delegation and attenuation, with multiple approaches to revocation.
- Threshold signatures can distribute signing power across a quorum.
- Revocation has operational freshness and availability requirements; it is not equivalent to deleting a record from an audit log.

Not established:
- That distributed authorization removes the need for an initial trust assumption.
- That threshold control makes a decision legitimate merely because the cryptographic threshold was met.
- That a delegation chain establishes the wisdom or justification of the original grant.
- That a credential can be revoked instantly everywhere in an asynchronous, partitioned system without additional assumptions or trade-offs.
- That a system can resolve conflicting claims to authority without a policy for resolving the conflict.
- That a cryptographically valid authority chain remains legitimate after the rules governing its root or delegation process change.

### Revised analytical conclusion

Distributed delegation is not the missing capability. Existing systems can represent, attenuate, compose, and verify delegated authority. Some can distribute authorization across multiple principals and support revocation.

The unresolved issue is the evolution and contestability of the authorization basis itself:

> How can a computational organization change, revoke, or dispute the policies and trust anchors from which delegated authority derives, while preserving an auditable account of which actions were valid under each historical authorization regime?

This is still a synthesis question. Existing work on trust management, capability security, revocation, distributed consensus, and normative-system change may already cover much of it. No novelty claim is justified.

### Next examination

Before proposing a design, compare:
- authorization under conflicting or concurrent trust roots;
- key compromise and recovery after compromise;
- revocation under network partitions and stale replicas;
- governance and rotation of threshold participants;
- bootstrap and re-bootstrap of trust anchors;
- delegation across administrative domains with incompatible policies;
- the difference between cryptographic validity, policy compliance, and institutional legitimacy.

The key test is whether these are genuinely one problem or several established problems that should remain separate.


## Conflicting authority claims and recovery after compromise

### Question

What can an organization do when two administrative domains assert incompatible authority, or when the trust anchor used to validate authority has itself been compromised?

These are related but distinct problems. Policy conflict concerns how multiple valid rules are interpreted together. Trust-root compromise concerns whether the mechanism used to establish validity can still be trusted at all.

### 1. Policy conflict has established combination mechanisms

OASIS XACML 3.0 specifies policy and rule combining algorithms, including:

- **Deny-overrides:** a denial takes priority over a permit.
- **Permit-overrides:** a permit takes priority over a denial.
- **First-applicable / ordered variants:** the result depends on policy ordering and applicability.
- **Only-one-applicable:** intended for cases where exactly one applicable policy is expected.

The algorithms also preserve indeterminate results in cases where evaluation uncertainty affects the outcome. This matters: a policy engine need not turn every conflict or evaluation failure into a confident authorization decision.

Source: OASIS, *eXtensible Access Control Markup Language (XACML) Version 3.0* (2013), especially Appendix C:
https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html

**Limit:** a combining algorithm presupposes a policy set and a chosen algorithm. It computes a result under those assumptions. It does not decide which independent institution has legitimate authority to select the algorithm, nor settle a dispute over the policy set itself. A technically deterministic result is not necessarily an institutionally accepted result.

### 2. TUF provides a concrete root-rotation protocol

The Update Framework (TUF) addresses secure software-update metadata and explicitly specifies key rotation.

A client begins with a trusted root copy provisioned through an out-of-band process. To accept a new root metadata version, it verifies signatures against both:
1. the threshold of keys in the currently trusted root; and
2. the threshold of keys declared by the proposed new root.

Root versions must be traversed sequentially. This makes the transition auditable and prevents an attacker from skipping directly to an arbitrary later version. Expiration also limits how long a repository can freeze a client on stale metadata.

TUF additionally distinguishes rollback, freeze, and fast-forward attacks. When timestamp or snapshot keys rotate, clients discard corresponding old metadata to recover from certain fast-forward attacks.

Sources:
- The Update Framework Specification, sections “Update the root role” and “Key management and migration”:
  https://github.com/theupdateframework/specification/blob/master/tuf-spec.md

This is stronger than merely publishing a new key or asking clients to trust a replacement certificate. It creates a verifiable transition from one trust configuration to the next.

**Critical boundary:** TUF's transition depends on satisfying the old root's threshold as well as the new root's threshold. If an attacker controls the old root threshold, they may be able to authorize an attacker-selected replacement root. The protocol cannot, by its own signatures, distinguish that malicious transition from a legitimate one. TUF explicitly assumes an initial trusted root is obtained out of band and does not attempt to solve secure bootstrapping for arbitrary installations.

Therefore, root rotation is not equivalent to recovery from total compromise of the authority needed to authorize root rotation.

### 3. Key-management guidance treats recovery as planned organizational procedure

NIST SP 800-57 Part 2 Rev. 1 says key-management specifications should describe recovery after compromise, corruption, or loss. This includes replacement keys/certificates, revocation, compromise notification, and reissuance of certificates with new public keys.

Source:
- NIST SP 800-57 Part 2 Rev. 1, section 4.10:
  https://doi.org/10.6028/NIST.SP.800-57pt2r1

This guidance reinforces that cryptographic key replacement is only one part of recovery. An organization also needs procedures, responsibilities, communications, and a way to distribute and install replacement trust material.

It does not, by itself, solve the hardest governance case: the body or people empowered to initiate recovery may be the compromised party.

### 4. The recovery problem has several distinct failure cases

The mechanisms above should not be treated as one generic “authority compromise” scenario:

- **Delegated key compromised, root intact:** an uncompromised parent authority can revoke or replace the delegated key.
- **One root key compromised, threshold intact:** a threshold-controlled root update may replace it while retaining a verifiable transition.
- **Root threshold compromised:** the attacker may be able to authorize a replacement trust configuration. Recovery may require a separate, previously established channel or independently held recovery authority.
- **Recovery authority unavailable:** a safe transition may be impossible without waiting for participants or using a separately specified emergency process.
- **Two legitimate domains disagree:** each may be internally consistent while their policies conflict. A policy-combination rule can resolve the computational result only if the domains have already agreed to that rule or accept the authority that selected it.
- **Participants have divergent or stale views:** some may accept a new root while others retain an old one. Versioning, expiration, authenticated distribution, and explicit reconciliation matter; a signed announcement alone does not guarantee universal convergence.

These cases have different safety and availability consequences. Rejecting every disputed update may preserve a conservative safety posture while preventing recovery. Accepting an update through an emergency channel may restore operation while introducing a new trust assumption.

### 5. Revised analytical distinctions

The evidence supports keeping at least four questions separate:

1. **Policy composition:** Given multiple policies, how is their combined effect computed?
2. **Authority resolution:** Which domain or principal is entitled to establish or change the governing policy?
3. **Trust-root continuity:** How can a new trust configuration be authenticated relative to the old one?
4. **Compromise recovery:** What happens when the old authority cannot safely authenticate its own replacement?

A fifth issue cuts across all four: **view convergence**. Different participants may receive updates at different times, retain different trust states, or disagree about which recovery procedure was valid.

### 6. What this establishes—and what it does not

Established:
- Formal policy-combination semantics exist.
- Threshold-controlled, versioned trust-root rotation exists.
- Key compromise, revocation, notification, and replacement are recognized key-management requirements.
- Secure update frameworks explicitly address rollback, freeze, and fast-forward attacks.

Not established:
- That one policy-combination algorithm can resolve disputes between autonomous institutions without a prior agreement about authority.
- That threshold signatures make an authority legitimate.
- That a system can recover safely after every key in its root threshold is compromised.
- That a universally accepted replacement trust anchor can be generated without some independent recovery assumption.
- That all participants can converge immediately during partitions or after conflicting updates.

### Current research question

The question is now narrower:

> When the authority that validates organizational rules is compromised or disputed, what independently grounded process can establish a replacement authority, and how can participants distinguish legitimate recovery from an attacker-authenticated change?

This is not yet evidence of a novel mechanism. It is a boundary question assembled from established policy-combination, key-management, and secure-update work.

### Next examination

Investigate the hardest case directly: recovery when the root threshold itself is compromised or unavailable. Compare independent recovery channels, pre-authorized recovery keys, social/institutional root-store decisions, threshold reconstitution, and transparency mechanisms. Examine the trade-offs between preventing attacker takeover, avoiding permanent lockout, and preserving a coherent historical record. Do not assume that one solution can satisfy all three.


## Recovery when the trust root itself fails

### Question

If the root authority's signing threshold is compromised, or its authorized recovery process is unavailable, what can establish a replacement trust anchor without simply trusting the compromised authority again?

This examination distinguishes key compromise from key loss, and cryptographic recovery from institutional reauthorization.

### 1. TUF explicitly identifies a limit to cryptographic root rotation

The current TUF specification distinguishes two cases:

- If fewer than the configured threshold of root keys are compromised, the repository can revoke the compromised keys through ordinary root rotation.
- If a threshold of root keys is compromised, the specification says root keys should be updated out of band. It warns that safe recovery from threshold compromise is nearly impossible and recommends making compromise of all offline root keys extremely difficult in the first place.

TUF clients initially receive a trusted root through an out-of-band process. Ordinary root rotation then requires signatures from both the currently trusted root threshold and the proposed new root threshold. This protects normal transitions, but cannot distinguish an attacker-authorized root replacement from a legitimate one once the old threshold is controlled by the attacker.

Sources:
- The Update Framework Specification, root role and root metadata update procedure:
  https://github.com/theupdateframework/specification/blob/master/tuf-spec.md

**Finding:** TUF does not claim that cryptography can recover from every root compromise. It makes the residual trust assumption explicit and moves catastrophic recovery outside the ordinary authenticated update chain.

### 2. DNSSEC root operations provide a concrete institutional recovery procedure

The Root Zone KSK Operator's October 2026 DNSSEC Practice Statement documents an emergency KSK rollover process.

For a suspected or known KSK compromise:
- The Root Key Signing Operator Security team assesses the situation and develops an action plan.
- Implementation requires approval from the Policy Management Authority (PMA) and PTI executive management.
- The operator maintains the capability to generate and publish an interim trust anchor within 48 hours.
- The interim anchor may facilitate an orderly automatic rollover to a new, sanctioned trust anchor generated at a later key ceremony.
- The community is informed through established communication channels.

For permanent key loss, the procedure also provides for a new or interim key, notice to validating resolvers, and a staged transition. The document states that resolvers that do not update their trust anchors will become inoperable once signing moves to the new anchor.

Sources:
- Root Zone KSK Operator, *DNSSEC Practice Statement*, 9th edition, 7 October 2026, sections 1.4, 4.5.3 and 4.5.4:
  https://www.iana.org/dnssec/procedures/ksk-operator/ksk-dps-20261007.html
- Root Zone KSK Operator, *Emergency KSK Rollover Plan*:
  https://www.iana.org/dnssec/procedures/ksk-operator/KSK_Emergency_Rollover_Plan_v3.6.pdf

This is a useful real-world precedent because it does not rely solely on signatures made by the key being replaced. It specifies distinct operational and policy roles, executive approval, an interim recovery capability, a later sanctioned key ceremony, public communication, and relying-party migration.

**Limit:** this does not eliminate the trust problem. It locates emergency authority in a documented institutional structure: the security team, PMA, PTI executive management, key-ceremony participants, and the relying-party community. The procedure assumes those roles and their governance remain sufficiently trustworthy. It is a governance arrangement, not a cryptographic proof that the decision is legitimate.

### 3. DNSSEC emergency rollover exposes a security/availability trade-off

RFC 6781 describes the consequences of a compromised DNSSEC key. Keeping the chain of trust intact during rollover can leave a window in which the compromised key can still authenticate attacker-controlled data. Breaking the chain can make the legitimate zone fail validation or become unavailable to validating clients.

The RFC therefore describes both emergency rollover approaches:
- Preserve the chain while introducing the new key and carefully coordinating parent DS records, signature expiry, and cache timing.
- Break the chain deliberately, accepting validation failure or insecure status during recovery.

Source:
- Kolkman, Mekking and Gieben, *DNSSEC Operational Practices, Version 2*, RFC 6781, sections 4.2 and 4.2.1:
  https://www.rfc-editor.org/rfc/rfc6781.html

This is a concrete instance of a more general trade-off: continuity of service can preserve a compromised trust path, while immediate rejection of that path can interrupt legitimate service. There is no universally correct choice independent of threat model and consequences.

### 4. Threshold cryptography distributes key control but does not settle recovery legitimacy

NIST's threshold-cryptography work describes schemes that distribute trust among human operators and allow cryptographic operations without reconstructing the private key in one place.

Source:
- NIST IR 8214A, *NIST Roadmap Toward Criteria for Threshold Schemes for Cryptographic Primitives*:
  https://doi.org/10.6028/NIST.IR.8214A

Threshold control reduces single-person or single-device compromise risk. But it does not by itself answer:
- Who selected the participants and threshold?
- Who may replace a participant who is unavailable or suspected of compromise?
- What if enough participants collude?
- What if the participant-selection policy is disputed?
- What authority can change the recovery policy?
- How do disconnected participants learn which replacement key is legitimate?

Threshold cryptography protects a decision procedure against some key-compromise patterns. It does not independently establish the legitimacy of the procedure or its governing institution.

### 5. Key loss and key compromise must not be conflated

The DNSSEC procedure makes this distinction operationally important.

- **Key loss:** the legitimate authority cannot sign, but there is no necessary evidence that an attacker can sign instead. A recovery key or interim trust anchor can restore operation.
- **Key compromise:** an attacker may still produce cryptographically valid signatures. A replacement must not merely be published; relying parties need a way to distinguish the legitimate recovery from attacker-authenticated state.
- **Authority compromise:** the people, organization, or governance process empowered to declare a key compromised or authorize replacement may themselves be compromised. This is more severe than loss of key material.

A process that handles key loss may fail under active compromise. A process that handles a compromised signing key may still fail if the institution authorizing the replacement is itself captured.

### 6. The independent recovery channel is a trust assumption, not an escape from trust

The mechanisms examined so far use different forms of independence:

- TUF: out-of-band root replacement.
- DNSSEC root operations: a separately specified institutional approval and key-ceremony process, with interim anchor capability and community notification.
- Threshold cryptography: distribution of signing power among multiple participants.
- DNSSEC rollover: coordination with parent-zone operators and relying parties, sometimes accepting a temporary break in validation.

Each reduces dependence on the ordinary compromised key path. None removes the need to trust something: a separate channel, an institutional body, a participant-selection process, a parent authority, or a set of relying parties willing to adopt the replacement.

The relevant question is therefore not whether a trustless recovery mechanism exists. The evidence does not support that framing. It is which trust assumptions are independent of the compromised mechanism, how those assumptions are established, and how they can themselves be challenged or replaced.

### 7. Revised conclusions

Established:
- Ordinary root rotation can be secured through old-root and new-root thresholds.
- TUF explicitly treats root-threshold compromise as requiring out-of-band recovery and warns that safe recovery is nearly impossible.
- DNSSEC root operations document an institutional emergency process with an interim trust anchor, policy and executive approvals, key ceremonies, public notice, and relying-party migration.
- Threshold cryptography distributes key-control risk but does not establish the legitimacy of participant selection or recovery policy.
- Emergency key rollover can require choosing between continued exposure to a compromised trust path and disruption of validation/service.

Not established:
- That a cryptographic protocol can determine which institution is legitimate after all relevant trust anchors are compromised.
- That out-of-band recovery is automatically trustworthy merely because it is separate from the ordinary protocol.
- That threshold reconstitution resolves a dispute over who may appoint the new threshold participants.
- That one recovery procedure can preserve security, availability, and universal agreement under every compromise and partition scenario.

### Current research question

> When the cryptographic root and its ordinary authorization path can no longer be trusted, how should a distributed organization identify and validate an independent recovery authority—and how can that recovery authority be contested or replaced without an infinite chain of prior authorities?

This remains a research question, not a proposed solution. The evidence points toward explicit, bounded trust assumptions and institutional recovery procedures, not the elimination of trust.

### Next examination

Compare how public trust ecosystems handle root distrust and replacement: browser root programs, certificate-authority incident response, and transparency logs. Examine who can distrust a root, how that decision reaches relying parties, how conflicting trust stores arise, and whether append-only evidence helps resolve disputes or merely records competing claims. Keep the distinction between technical trust-anchor replacement and institutional recognition central.
