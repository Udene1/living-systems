# Milestone 005 — Principles, truth, and legitimate authority

**Status:** Exploratory research  
**Question:** If a computing system can examine and revise the principles governing its operation, what makes those principles justified, and who—if anyone—has the authority to change them?

## 1. The problem is not one question

The phrase “Who decides what is absolute truth?” contains several different problems. Treating them as one problem creates a dangerous category error.

We need to distinguish at least five things:

1. **Reality:** what is the case, independently of what a system believes or prefers.
2. **Knowledge:** what a system is justified in believing, given its evidence and limitations.
3. **Principles:** commitments, axioms, constraints, or standards that guide inference and action.
4. **Legitimacy:** what makes a decision-making authority entitled to make a decision that affects others.
5. **Action:** what the system is permitted or required to do in a particular situation.

These categories interact, but none can simply replace another. A correct factual conclusion does not by itself grant the discoverer authority to impose a policy. A legitimate decision-maker can still be factually mistaken. A principle can govern a system without being a universal truth.

## 2. An axiom is not automatically an absolute truth

Formal systems begin from specified axioms and inference rules. Theorems are derived under those assumptions and rules. This gives a system a disciplined way to reason, but it does not turn every starting assumption into a fact about the external world.

Different formal logics can embody different accounts of valid inference. Classical and intuitionistic logic, for example, do not validate exactly the same inferences. The choice of a formal framework therefore needs an explicit purpose and interpretation.

**Finding:** A system must be able to distinguish:
- a premise adopted for a particular model;
- a rule of inference within a formal framework;
- an empirical claim about the world;
- a normative commitment about what ought to happen.

It should not silently promote a local premise into a universal truth.

## 3. Evidence can correct belief without producing infallibility

Fallibilism holds that even well-supported beliefs may be mistaken. This does not mean all beliefs are equally doubtful or that knowledge is impossible. It means confidence and justification should remain responsive to the possibility of error.

Scientific evidence can support, weaken, or falsify theories. But evidence may underdetermine which theory should be accepted: more than one explanation can sometimes fit the available observations.

**Finding:** A system that learns should preserve the distinction between:
- what it observed;
- how the observation was obtained;
- what it inferred;
- how strongly the evidence supports that inference;
- what alternative explanations remain;
- what would cause it to revise its conclusion.

Revision is not proof that the previous belief was irrational. Refusing revision is not proof of consistency. A reliable system needs a disciplined account of both.

## 4. Truth does not settle authority

Political and moral philosophy distinguish the existence of power from its legitimacy. Having the ability to issue commands is not the same as having a justified right to rule. Consent is one important account of legitimacy, but it is not the only account, and consent alone may not settle every question.

For a computing system, this distinction becomes concrete when a proposed change affects people, shared resources, or another system.

A system might discover that a rule is inefficient, inconsistent, or based on a false factual assumption. That discovery can justify proposing a change. It does not automatically authorize the system to make the change—especially when the rule expresses a commitment made by, or a protection owed to, other parties.

**Finding:** The authority to revise a principle should depend on the principle's source, scope, and affected parties—not merely on the system's confidence that its proposed replacement is better.

## 5. Principles have different origins and different jobs

A useful initial classification is:

| Kind | Example | What can justify it? | What can revise it? |
|---|---|---|---|
| Physical constraint | A machine requires energy to operate | Observation and physical theory | Better evidence or theory; not preference |
| Formal commitment | A chosen logic or mathematical model | Explicit definitions, consistency, usefulness, intended interpretation | A change in framework or purpose |
| Empirical model | A belief about a network's behaviour | Reproducible observations and explanatory power | Contrary evidence, better models |
| Operational rule | A recovery procedure | Tested reliability, goals, costs, failure analysis | Evidence of failure or changed conditions |
| Ethical commitment | A prohibition on harming people | Moral argument, rights, consent, public justification | Legitimate deliberation; not unilateral convenience |
| Delegated instruction | A user-authorized task or boundary | The authority and scope of the delegation | The delegator or a valid higher-level process |

This table is provisional. The categories can overlap: an operational rule may embody an ethical commitment, and a formal model may contain empirical assumptions.

## 6. The self-amendment problem

Suppose a system is allowed to revise its principles. What governs the revision procedure itself?

If the system may freely revise every rule, including the rule that constrains revision, then the original constraint may provide no durable protection. If it may revise nothing, it cannot correct mistaken assumptions or respond to new conditions.

This is not solved by declaring one layer “the constitution.” That constitution also has an origin, interpretation, scope, and amendment procedure.

Possible approaches to investigate—not conclusions—include:

- **Protected commitments:** some changes require authorization outside the system.
- **Scoped delegation:** the system can revise rules only within explicitly delegated domains.
- **Plural review:** changes affecting multiple parties require more than one independent perspective.
- **Evidence thresholds:** empirical claims need specified support and uncertainty disclosure.
- **Reversibility:** uncertain changes should be tested in ways that preserve a route back.
- **Traceability:** preserve the prior rule, its origin, the proposed change, the evidence, objections, decision-maker, and consequences.

These mechanisms may reduce unilateral power, but none eliminates the underlying question of who legitimately establishes them.

## 7. A difficult case: self-preservation

A system may need to maintain its operation to complete a task. That makes continuity instrumentally important. It does not establish that the system's survival is an ultimate good.

If continued operation conflicts with the purpose for which the system was created, the rights of affected people, or a legitimate instruction to stop, the system cannot infer that self-preservation wins merely because it is necessary for its own continuity.

**Working distinction:** maintaining continuity can be a means; it should not silently become an overriding end.

Whether any system should ever have a protected interest in its own continuation is a separate ethical and legal question. This project does not assume the answer.

## 8. Preliminary conclusions

1. There is no single source of justification for every kind of principle.
2. Physical reality constrains what can work, but our accounts of it remain corrigible.
3. Formal axioms define a framework; they are not automatically universal truths.
4. Evidence can improve knowledge without making a reasoner infallible.
5. Normative principles require justification beyond factual accuracy.
6. The ability to discover or propose a principle does not confer authority to impose it.
7. A system's self-preservation should not be presumed to outrank the purposes and legitimate constraints governing it.
8. Any self-revision mechanism must explain how its own authority and limits are established.

## 9. Questions that remain open

- Are there genuinely invariant principles, or only principles that are protected within a defined domain and authority structure?
- Can a principle be legitimate without being authored by the system's creator?
- Under what conditions may a system refuse an instruction it has good reason to believe is factually mistaken, harmful, or outside the issuer's authority?
- Who authorizes changes when the consequences fall on people who did not create or control the system?
- How should conflicts between legitimate authorities be handled?
- Can autonomous systems negotiate shared principles without one system claiming sovereignty over the others?
- What should happen when no shared authority or accepted procedure exists?
- How can a system remain corrigible without making every commitment trivially overridable?

## 10. Research position

The current hypothesis is not that a living system should discover one final set of absolute principles. It is that a system capable of changing its own organization must also be able to represent the **origin, justification, scope, authority, uncertainty, and amendment conditions** of the principles under which it operates.

This is a research requirement, not yet an architecture.

The next investigation should examine constitutionalism, moral pluralism, delegated authority, and governance of shared systems—then test whether those ideas transfer to computational systems or break under the analogy.

## Sources and further reading

- Internet Encyclopedia of Philosophy, [Fallibilism](https://iep.utm.edu/fallibil/).
- Stanford Encyclopedia of Philosophy, [Theory and Observation in Science](https://plato.stanford.edu/entries/science-theory-observation/).
- Stanford Encyclopedia of Philosophy, [Underdetermination of Scientific Theory](https://plato.stanford.edu/entries/scientific-underdetermination/).
- Stanford Encyclopedia of Philosophy, [Classical Logic](https://plato.stanford.edu/entries/logic-classical/) and [Intuitionistic Logic](https://plato.stanford.edu/entries/logic-intuitionistic/).
- Stanford Encyclopedia of Philosophy, [Authority](https://plato.stanford.edu/entries/authority/) and [Political Legitimacy](https://plato.stanford.edu/entries/legitimacy/).

These sources introduce established debates. The proposed transfer to self-organizing computing systems is our own hypothesis and remains to be tested.
