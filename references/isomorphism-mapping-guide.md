# Cross-Domain Isomorphism Mapping Guide

## Objective

Convert an unfamiliar target curriculum into compact structural weights rooted in the learner's native discipline. When working memory is constrained, storing 11 structural analogies and decoding terminology on demand outperforms brute-force memorization of 100 disconnected paragraphs.

## Validity Rules for a Structural Mapping

A useful mapping satisfies three strict criteria:

1. **Direction-preserving mechanics.** Changing an input variable in the home primitive must predict the exact direction of change in the target concept. If raising price lowers demand less sharply for essential care, mapping elasticity to log-derivative sensitivity ($\partial \ln Q / \partial \ln P$) preserves magnitude and sign. A loose poetic metaphor fails this test and should be discarded.
2. **Failure-mode correspondence.** Good mappings predict where the target system breaks. Mapping fee-for-service and DRG reimbursement to different loss functions immediately predicts why FFS overfits service volume (unnecessary diagnostics) while DRG overfits per-case cost (premature discharge or dumping complex patients).
3. **Explicit seam warning.** Every analogy breaks at a boundary. State the one place where the target discipline diverges from the home primitive so the learner never writes an erroneous transfer claim on the exam.

## Domain Anchor Patterns

Use the table matching the learner's home field as a starting vocabulary:

| Learner Home Field | High-Leverage Native Primitives | Strong Target Transfers |
| :--- | :--- | :--- |
| Computer Science / ML | Objective functions, reward hacking, OOD shift, policy drift, DAG topological flow, Pareto frontier, discount factor $\gamma$, A/B testing and confounders, cache vs. throughput trade-offs | Economics, public policy, epidemiology, operations, organizational design, bio-signaling |
| Physics / Mechanical Engineering | Conservation laws, equilibrium stability, feedback loops, damping, gradients, boundary conditions, hysteresis | Macroeconomics, pharmacology, physiology, climate systems, supply chains |
| Finance / Quantitative Modeling | Risk pooling, variance reduction, discounting, moral hazard, principal-agent contracts, option value | Healthcare systems, law, insurance, environmental policy, project evaluation |
| Medicine / Biology | Homeostasis, positive/negative feedback, triage, sensitivity/specificity, dose-response curves, half-life | Machine learning evaluation, systems reliability, cybersecurity, economics |

## Chapter Compression Template

Write every chapter briefing card in the study handbook and quiz engine using exactly four compact slots (target total: under 140 words or 220 Chinese characters):

1. **Native Primitive (1 sentence):** State the structural equivalence directly.
2. **Real Case Anchor (1 to 2 sentences):** Ground the mechanism in one concrete domain event that appears in lectures or past exams.
3. **Exam Decoder (3 to 5 bullet keys):** Pair each native insight with the exact target-discipline term expected by graders.
4. **Trap Boundary (1 sentence):** Name the single most common multiple-choice confusion or analogy seam.

## Anti-Patterns to Reject

- Never force an analogy when a plain factual definition is shorter than the metaphor.
- Never replace official exam terminology with home-domain jargon in model answers. The home primitive is an internal compression key; the output must always decode back to the grader's exact scoring vocabulary.
- Never stack multiple analogies for one concept. One faithful mechanism beats three mixed metaphors.
