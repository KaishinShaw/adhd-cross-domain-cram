# Selective Cross-Domain Analogy Guide

## Objective

Lower the comprehension barrier for genuinely complex or counter-intuitive mechanisms by anchoring them to intuition from the learner's home discipline, while keeping straightforward definitions and factual lists clean, direct, and free of forced metaphors.

## The Selectivity Rule (Use Analogies Where They Pay Off)

Forced 1-to-1 mapping of every bullet point creates analogy bloat and doubles working-memory cost (the learner ends up memorizing both the target definition and an artificial metaphor). Apply a strict two-bucket triage:

- **Use a home-domain analogy** when a concept involves multi-variable coupling, nonlinear sensitivity, feedback instability, distribution shift, conservation boundaries, or counterfactual causal identification.
- **Skip the analogy and write direct prose** when a concept is an institutional taxonomy, a plain accounting rule, a historical timeline, or a straightforward definition that is clearer on its own with one concrete real-world example.

## Validity Rules for a Structural Analogy

When an analogy earns its place, it must satisfy three criteria:

1. **Direction-preserving mechanics.** Changing an input variable in the home primitive must predict the exact direction of change in the target system. Mapping inelastic medical care ($|E_d| < 1$) to a high-stiffness steel column (large price stress causes minimal demand strain) preserves both sign and magnitude.
2. **Failure-mode correspondence.** Strong analogies predict how the target system breaks. Mapping a 95% hospital bed occupancy rate to a structure operating at safety factor $SF = 1.0$ immediately explains why zero-redundancy systems look efficient in steady state yet fracture under surge loads.
3. **Explicit seam warning.** Every analogy breaks at a boundary. State the one point where the target discipline diverges from the physical, computational, or financial primitive so the learner never writes a mistaken transfer claim on the exam.

## Home-Domain Anchor Vocabularies

Select one or blend two rows matching the learner's real background (never invent familiarity the learner does not have):

| Learner Home Field | High-Leverage Native Primitives | Complex Target Mechanisms Illuminated |
| :--- | :--- | :--- |
| Computer Science / ML | Objective functions, reward hacking, OOD shift, policy drift, DAG topological flow, Pareto frontier, discount factor $\gamma$, A/B testing and confounders | Incentive misalignment, insurance failure modes, cost allocation order, multi-objective trade-offs, policy causal inference |
| Physics / Mechanical Engineering | Stiffness vs. compliance, inertia and thermal capacity, control-volume flow vs. stock, statistical-mechanics ensemble average, damping and positive feedback, safety factor $SF$, differential common-mode rejection (CMRR), bench test vs. road test | Price/supply elasticity, national accounting boundaries, risk pooling via law of large numbers, supplier-induced demand, bed redundancy, efficacy vs. effectiveness, DID causal inference |
| Finance / Quantitative Modeling | Risk pooling, variance reduction, discounting, moral hazard, principal-agent contracts, option value | Insurance design, capital investment, reimbursement contracts, public-private risk allocation |
| Medicine / Biology | Homeostasis, positive/negative feedback, triage, sensitivity/specificity, dose-response curves, half-life | Machine learning evaluation, systems reliability, cybersecurity, macro/microeconomic stabilizers |
| Humanities / Law / Design | Burden of proof, statutory standing, incentive externalities, user-journey friction, constraint trade-offs, institutional checks and balances | Public policy governance, regulatory failure, contract design, system usability and service responsiveness |

## Anti-Patterns to Reject

- Never force an analogy onto every bullet point in a chapter; 2 to 4 crisp analogies per chapter for the hardest mechanisms beat 15 stretched metaphors.
- Never replace official exam terminology with home-domain jargon in final model answers. Always decode back to the exact scoring language graders expect.
- Never collapse explanations into cryptic 8-word fragments when the learner has zero prior lectures; write smooth causal prose that bridges intuition cleanly to formal definitions.
