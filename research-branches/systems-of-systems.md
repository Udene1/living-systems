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
