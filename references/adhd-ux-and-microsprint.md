# ADHD UX, Working-Memory Prosthetics, and Micro-Sprint Protocol

## Designing for Executive Dysfunction

Executive dysfunction strikes hardest at transitions: choosing what to open, switching tabs, resuming after an interruption, and judging when a task is finished. Every study artifact must eliminate transition decisions.

### 1. Single Executive Hub (`study/index.html`)

- Display one unambiguous next-action card at the top of the viewport (Sprint number, exact 15-minute scope, single click target).
- Embed a lightweight two-state timer (15 minutes work, 3 minutes physical reset) directly in the header so the learner never opens a phone or external timer app that invites distraction.
- Persist sprint checkmarks in browser `localStorage` and mirror milestone state into plain-text `study/PROGRESS_CARD.md` so the agent and learner share identical memory across sessions.

### 2. Anti-Wall-of-Text Without Anti-Readability Compression

- Avoid both extremes: dumping 40,000 characters onto one endless page triggers ADHD avoidance, while compressing 11 chapters into cryptic telegram bullets forces zero-background learners to guess missing causal steps.
- **Solution: Per-chapter standalone readable pages (`study/chapters/ch01.html` .. `chNN.html`).** Give each chapter 2,500 to 4,200 characters of flowing, first-principles prose, grounded policy stories, worked examples, and single-choice distractor breakdowns, paired with clean top/bottom navigation (`Dashboard` / `Prev` / `Next` / `Practice This Chapter's 10 Questions`). Keep a separate compact quick-review sheet for the final 10 minutes before the exam.
- Use clear section cards, generous whitespace, collapsible mind maps, and structural badges (`[红·名解]`, never color alone).
- For multi-chapter courses (6+ units), delegate authoring across parallel subagents (1 to 2 chapters per worker, zero overlapping write targets) so each chapter receives full un-diluted context attention before deterministic assembly and independent verification.

### 3. Single-Card Focus Mode and Short-Cycle Leitner Queue (`study/04-cram-quest.html`)

Working-memory deficits cause missed facts to evaporate within minutes if review waits until tomorrow. Implement a tight short-cycle re-queue loop directly in the offline quiz page:

- **One item per screen.** Show either one 30-second mechanism card or one question at a time. Hide upcoming questions.
- **Immediate micro-feedback.** Show the exact reason an answer is right or wrong plus the source citation immediately after selection.
- **3-question re-queue rule.** When the learner misses a question or clicks Vague on a self-graded card, re-insert that item exactly 3 positions ahead in the active queue. Require 2 consecutive correct recalls before retiring the item from the active pool.
- **Dual-channel audio encoding.** Include a one-click read-aloud button powered by the browser native `window.speechSynthesis` API so fatigued readers can absorb definitions and frameworks through both visual and auditory channels.
- **Exportable mistake payload.** Provide a one-click Copy Mistakes button that formats failed items as clean Markdown ready to paste back into the agent chat for targeted Socratic remediation.

## Micro-Sprint Scheduling Rules

For an 18 to 26 hour exam window:

- Split waking study hours into discrete **15 to 20 minute sprints** separated by **3 to 5 minute physical breaks** (stand up, hydrate, look away from the screen).
- Inside each chapter sprint, dedicate the first 5 minutes to reading the compact isomorphism and case card, then immediately spend 10 to 15 minutes answering active-recall questions on that exact chapter.
- Reserve meals, showers, and commutes for passive NotebookLM audio overview playback at 1.25x to 1.5x speed rather than screen reading.
- Enforce a **7-hour continuous sleep block** overnight. Sleep deprivation hits ADHD working-memory retrieval disproportionately hard and destroys essay organization the next day.
- Schedule the final **timed mock exam** 3 to 5 hours before the real exam, followed exclusively by missed-item repair and top-level framework review. Introduce zero new fringe topics in the final 2 hours.

## Progress Card Schema (`study/PROGRESS_CARD.md`)

Keep this file under 40 lines so both the learner and any fresh agent session can load complete state in 5 seconds:

```markdown
# Progress Card

- Exam: <Course Name> | Start: <YYYY-MM-DD HH:MM> | Format: <Question Types>
- Home Domain(s): <e.g., CS + Physics/Mechanical Engineering>
- Current Sprint: Sprint <N> / <Total>
- Next Single Action: <One concrete 15-min task>

## Chapter Mastery (0 = Unseen, 3 = Recall with Hints, 5 = Exam Ready)
| Ch | Topic | Priority | Mastery (0-5) | Open Gaps |
| :--- | :--- | :--- | :--- | :--- |
| 01 | ... | S | 0 | ... |

## Active Top Mistakes (Max 5)
1. ...
```
