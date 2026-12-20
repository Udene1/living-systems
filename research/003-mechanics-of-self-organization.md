# Milestone 003 — The mechanics of self-organization

**Status:** Preliminary research  
**Date:** 2026-12-20  
**Classification:** Literature findings and working hypotheses; not an architecture proposal

## 1. Research question

How can a system produce, maintain, and reorganize the mechanisms that make its continued operation possible?

This question is more demanding than asking whether software can modify itself. Self-modification, self-organization, self-maintenance, and capability creation are distinct phenomena. They must not be collapsed into one vague notion of autonomy.

## 2. A necessary distinction: two dimensions of autonomy

Vernon, Lowe, Thill, and Ziemke distinguish **behavioral autonomy** from **constitutive autonomy**.

- Behavioral autonomy concerns how a system regulates its interaction with its environment, including its degree of self-determination and ability to pursue goals.
- Constitutive autonomy concerns the internal organization and processes through which a system maintains itself as an identifiable entity.

These dimensions are related but not interchangeable. A system may act independently in its environment while depending on externally maintained infrastructure, fixed mechanisms, or human operators for its own continued constitution.

This is an important warning for Living Systems: independence in task execution does not establish independence in maintaining the conditions of operation.

Source: Vernon et al. (2015), *Embodied cognition and circular causality*, sections 2–3.  
https://pmc.ncbi.nlm.nih.gov/articles/PMC4626623/

## 3. Self-organization is not merely self-modification

A commonly used definition describes self-organization as the emergence of global patterns from interactions among local components, where the local interaction rules do not require access to the global pattern.

This differs from a centrally specified design in which a controller directly dictates the complete global arrangement.

However, self-organization should not be romanticized. A decentralized process can produce stable, unstable, useful, harmful, or irrelevant patterns. The fact that order emerges does not mean the order is beneficial, robust, intelligent, or aligned with any purpose.

The literature also distinguishes emergence from self-organization, while noting that the concepts often interact. In some accounts, emergent organization involves reciprocal influence: local interactions produce global patterns, and the resulting global organization constrains subsequent local interactions.

**Research implication:** A system that merely runs a predefined self-reconfiguration algorithm may be adaptive without being self-organizing in the stronger sense. We need to examine where the rules of interaction originate, how they change, and how global organization constrains local processes.

Source: Vernon et al. (2015), section 3.1.  
https://pmc.ncbi.nlm.nih.gov/articles/PMC4626623/

## 4. Organizational closure and recursive self-maintenance

Francisco Varela's account of organizational closure describes a network of processes that recursively depend on one another and, through those dependencies, constitute the system as a recognizable unity.

This is not the same as physical isolation. Biological autonomous systems remain materially and energetically dependent on their environments. The relevant closure is organizational: processes participate in the network that realizes and maintains the system.

The 2015 review distinguishes:
- **Operational closure:** a system's operations form a self-referentially organized domain, while the system remains coupled to its environment.
- **Organizational closure:** a stronger condition involving self-production or self-construction.
- **Recursive self-maintenance:** a system can recruit or deploy different maintenance processes as environmental conditions change.

This distinction corrects a possible misunderstanding in our earlier discussion: autonomy must not be interpreted as requiring a system to be materially self-sufficient or sealed off from external resources.

Source: Vernon et al. (2015), sections 3.2–3.3.  
https://pmc.ncbi.nlm.nih.gov/articles/PMC4626623/

## 5. Local-to-global and global-to-local causation

One of the most useful mechanisms in the literature is reciprocal determination across levels:

1. Local components interact.
2. Their interactions produce larger-scale patterns or organization.
3. The resulting global organization constrains the behaviour and interactions of local components.
4. Those local interactions can, in turn, alter the global organization.

This is not simply a hierarchy in which a top-level controller issues commands downward. Nor is it a collection of independent parts whose behaviour can be understood without reference to the whole.

It suggests a dynamic relationship between component activity and system-level organization.

**Working hypothesis:** If Living Systems is to investigate genuine organizational self-reconstruction, it may need mechanisms through which system-level organization both emerges from and constrains the processes that constitute it.

This is a conceptual hypothesis, not yet a computational design.

## 6. Ashby's ultrastability: adaptation can alter the regulator

W. Ross Ashby's *Design for a Brain* provides an important formal predecessor.

Ashby distinguishes ordinary regulation from a second, slower feedback process that changes parameters of the system when ordinary regulation cannot keep essential variables within viable limits.

In simplified terms:
- First-order regulation changes the system's response to disturbances.
- A second regulatory process changes parameters that determine how first-order regulation behaves.

Ashby's account is significant because it treats adaptation as potentially involving changes to the mechanisms of regulation, rather than only changes to immediate behaviour.

But ultrastability is not equivalent to unrestricted self-organization or open-ended capability creation. It describes a particular adaptive mechanism under specified conditions.

Primary source: W. Ross Ashby, *Design for a Brain*, 2nd revised edition (1960), especially chapters 7–9.  
https://ashby.info/Ashby%20-%20Design%20for%20a%20Brain%20-%20The%20Origin%20of%20Adaptive%20Behavior.pdf

Publisher record: https://link.springer.com/book/10.1007/978-94-015-1320-3

## 7. A provisional ladder of change

The following is a research distinction proposed for this project. It is not a universally accepted taxonomy.

| Level | Type of change | What changes? |
|---|---|---|
| 1 | Operational adaptation | The system changes what it does within its current organization. |
| 2 | Structural adaptation | Components, parameters, or connections are replaced or rearranged. |
| 3 | Regulatory adaptation | The mechanisms that govern adaptation are themselves modified. |
| 4 | Organizational reconstruction | The relationships and processes that constitute the system are reorganized. |
| 5 | Capability generation | The system produces or acquires a capability not already available within its current repertoire. |

These levels may overlap. They are not necessarily strictly ordered, and capability generation may occur at several levels.

The key unresolved issue is whether levels 4 and 5 can be achieved in a coherent, sustained, and verifiable way by a computational system.

## 8. Important correction: autonomy is not resource independence

Living systems are dissipative: they require flows of matter and energy to remain far from thermodynamic equilibrium. They must interact with their environments to acquire resources and compensate for damage.

A computational system would likewise depend on physical resources: energy, processors, memory, storage, networks, and often externally operated services.

Therefore, a plausible computational autonomy theory cannot define autonomy as the absence of external dependencies.

A better question is whether the system can understand, regulate, negotiate, and adapt its dependencies while preserving its organization and pursuing its legitimate objectives.

Source: Vernon et al. (2015), section 2.  
https://pmc.ncbi.nlm.nih.gov/articles/PMC4626623/

## 9. Preliminary findings

### Established in the literature

- Behavioral autonomy and constitutive autonomy are distinguishable.
- Self-organization can arise through local interactions without a central specification of the global pattern.
- Organizational closure describes recursive dependencies among processes that constitute a system.
- Some theories distinguish operational closure from the stronger idea of organizational closure involving self-production or self-construction.
- Ashby's ultrastability provides a formal account of adaptation that can modify regulatory parameters.
- Autonomous biological systems remain materially and energetically coupled to their environments.

### Working hypotheses for Living Systems

- A computing paradigm may need to treat the maintenance and reconstruction of its own organization as a first-class problem.
- The relationship between local processes and global organization may be more fundamental than a fixed application/component hierarchy.
- Capability generation may require more than self-modification: it may require the ability to create and validate new organizational processes.
- The system's dependencies on external resources should be explicit parts of its self-maintenance model.

### Not established

- That a software system can satisfy a rigorous account of organizational closure.
- That organizational closure is necessary for the computing paradigm we are investigating.
- That self-organizing mechanisms can reliably generate useful new computational capabilities.
- That a system can safely revise the processes responsible for preserving its own organization.
- That any of these properties would make a computational system alive.

## 10. Questions for the next investigation

1. What is the computational analogue, if any, of a process that produces the components and relationships that produce it?
2. Can organizational closure be meaningfully defined for systems that depend on external operating systems, cloud infrastructure, model providers, and human authorization?
3. How can a system distinguish a change that preserves its organization from one that destroys it?
4. Can a system change its own regulatory mechanisms without losing the ability to evaluate the consequences?
5. What is the difference between generating a new capability and merely assembling capabilities that were already available?
6. Can organizational self-maintenance and externally imposed objectives coexist without contradiction?

## 11. Sources

1. Vernon, D., Lowe, R., Thill, S., & Ziemke, T. (2015). *Embodied cognition and circular causality: on the role of constitutive autonomy in the reciprocal coupling of perception and action*. Frontiers in Psychology, 6, 1660. https://doi.org/10.3389/fpsyg.2015.01660
2. Ashby, W. R. (1960). *Design for a Brain: The Origin of Adaptive Behavior* (2nd revised ed.). John Wiley & Sons. https://doi.org/10.1007/978-94-015-1320-3
3. Camazine, S. et al. (2001). *Self-Organization in Biological Systems*. Princeton University Press. https://press.princeton.edu/books/paperback/9780691116242/self-organization-in-biological-systems

---

**Research discipline:** This milestone maps concepts and distinctions. It does not claim novelty, settle the definition of Living Systems, or propose an implementation.
