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
