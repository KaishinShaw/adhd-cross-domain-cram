---
name: adhd-cross-domain-cram
description: Use when a learner with ADHD, executive dysfunction, or working-memory impairment must learn an unfamiliar cross-domain subject or prepare for a closed-book or open-book exam under severe time pressure (12 to 72 hours), especially with missed lectures, disorganized course archives, or heavy terminology load.
---

# ADHD Cross-Domain Cram

An execution-first study engineering skill for learners who bring strong intuition in one home discipline (such as computer science, physics, or engineering) into an unfamiliar target discipline under tight deadlines, while operating with ADHD or working-memory constraints.

## Core Design Principles

1. **Audit raw evidence before accepting assumed priorities.** Learners who skipped lectures often guess file importance by filename. Inspect actual character counts, image ratios, creation dates, and exam years first, then challenge wrong rankings with concrete data.
2. **Apply cross-domain analogies selectively to complex mechanisms.** Working memory fails when asked to cold-store opaque multi-variable dynamics. Map genuinely counter-intuitive mechanisms onto structural primitives from the learner's home discipline (such as CS, physics/mechanical engineering, finance, or biology), while explaining straightforward definitions and factual lists directly in clear prose with real-world examples. Never force artificial analogies onto simple terms.
3. **Trade tokens for clarity without creating a single-page wall of text.** Ultra-terse telegram bullets raise cognitive load for zero-background learners because they hide causal links. Write full, flowing, first-principles prose and isolate each chapter into its own dedicated readable page (`study/chapters/ch01.html` through `chNN.html`), delegating chapter authoring across parallel subagents (Map-Reduce) so every chapter gets full context attention.
4. **Externalize executive function into a single entry point.** Multiple folders and two-hour study blocks trigger avoidance and decision paralysis. Route the entire workflow through one dashboard (`study/index.html`) showing one 15-to-20-minute micro-sprint at a time, backed by a plain-text `PROGRESS_CARD.md` so session resets never lose state.
5. **Enforce short-cycle active recall over passive reading.** Passive rereading produces an illusion of competence and collapses under closed-book stress. Every micro-sprint alternates reading one focused chapter page with single-card active recall featuring full distractor-level explanations, re-queuing missed items within 3 questions until answered correctly twice in a row.
6. **Protect declarative sleep consolidation.** Pulling an all-nighter before a conceptual exam degrades prefrontal retrieval more than 4 extra hours of cramming can recover. Cap daytime execution and schedule a continuous 7-hour sleep window whenever total lead time exceeds 18 hours.

## Workflow

### Phase 1: Read-Only Triage and Calibration

Run the bundled zero-dependency inspector before extracting archives or building notes:

```bash
python3 .agents/skills/adhd-cross-domain-cram/scripts/inspect_materials.py .
```

Check four signals from the audit output:
- Archive bloat and noise (plagiarism checks, outdated term papers, oversized statistical yearbooks). Quarantine these into a skip manifest instead of polluting the workspace or RAG context.
- Recency and alignment of study guides versus past papers (distinguish recent course-matched exams from decade-old or cross-listed exams).
- Text-to-image ratio in `.docx` and `.pdf` files (heavy screenshot decks yield low text density per minute compared to text-layered study guides).
- Visual semantic encodings inside PDFs (for example, color-coded fonts parsed via `pdftohtml -i -xml -stdout`).

Read [references/corpus-triage-protocol.md](references/corpus-triage-protocol.md) for exact extraction rules and LibreOffice `.doc` conversion patterns.

Ask at most 3 to 5 high-leverage calibration questions before committing to a build: exact exam start time, confirmed question types (multiple choice, definitions, short answer, essays, calculations), target score band, home-domain background, and approval of evidence-adjusted material tiers.

### Phase 2: Build the Structured Corpus and Audio Pack

Write a deterministic extraction script using standard library tools and local system binaries (`pdftohtml -i -xml`, `pdftotext`, `libreoffice --headless`, `zipfile` with UTF-8 / GB18030 filename fallback). Produce two clean directories:
- `corpus/tier1/` through `corpus/tier4/`: Markdown files ordered strictly by exam signal strength, preserving PDF color tags or author emphasis markers.
- `notebooklm_pack/`: 8 to 12 highest-signal source files renamed cleanly for 30-second upload to Google NotebookLM web UI, enabling passive audio review during meals, showers, and commutes without wasting time configuring unofficial API wrappers.

### Phase 3: Selective Cross-Domain Analogy Design

Read [references/isomorphism-mapping-guide.md](references/isomorphism-mapping-guide.md) before writing study guides.

Audit each chapter and separate concepts into two buckets before drafting:
- **Complex multi-variable mechanisms** (nonlinear sensitivity, feedback loops, information asymmetry, conservation constraints, causal confounding): pair with one faithful home-domain analogy plus an explicit seam warning where the analogy stops applying.
- **Straightforward definitions, taxonomies, and policy lists**: explain directly in clear, natural prose anchored by concrete domain cases rather than forcing artificial metaphors.

### Phase 4: Parallel Deep Chapter Authoring and ADHD-Safe Artifacts

Read [references/adhd-ux-and-microsprint.md](references/adhd-ux-and-microsprint.md) for layout, focus-mode, and Leitner queue specifications.

For courses with 6+ chapters, fan out chapter authoring across parallel subagents (1 to 2 chapters per subagent, zero overlapping write paths, each reading strictly its assigned corpus slices) to maximize prose depth and avoid context dilution, then assemble and verify deterministically in the coordinator.

Deliver decoupled offline artifacts inside `study/`:
1. `study/index.html`: Single executive-function dashboard with one visible next action, built-in 15-minute sprint / 3-minute break timer, direct chapter grid, and `localStorage` sprint checklist.
2. `study/00-exam-heatmap.html`: Cross-tabulated past-exam frequency table with sorting and filtering, plus a full scoring-point breakdown of the most recent exam paper.
3. `study/chapters/ch01.html` .. `chNN.html` (deep readable guides, 2,500 to 4,200 characters per chapter of flowing causal prose + cases + worked exam answers + prev/next/quiz navigation) paired with a compact quick-review sheet (`study/01-handbook.html`) for the final 10 minutes before the exam.
4. `study/02-calculation-playbook.html`: Step-by-step formula and worked-example sheet covering quantitative patterns.
5. `study/03-mindmap.html`: 100% offline collapsible interactive SVG mind map so the learner expands only the active chapter.
6. `study/04-cram-quest.html` + `study/05-anki-flashcards.tsv`: Single-card focus-mode offline quiz app (8 to 10 questions per chapter, rich explanations detailing both why the right answer holds and why distractors fail, Web Speech read-aloud, and a 3-item Leitner re-queue rule) paired with atomic Anki TSV cards.

### Phase 5: Live Single-Question Socratic Loop

Initialize `study/PROGRESS_CARD.md` (current sprint, 0 to 5 mastery rating per chapter, next single action) and `study/mistake_log.md`.

During interactive review sessions:
- Present exactly one question per turn. Never dump a list of 10 questions at once.
- Wait for the learner's terse keyword answer before revealing scoring points.
- Grade strictly against the extracted `corpus/` with explicit file and page citations.
- Explain missed logic in two sentences using the home-domain primitive first, then log the gap into `study/mistake_log.md` and update `study/PROGRESS_CARD.md`.
- Run one timed mock exam matching the exact confirmed question counts 3 to 5 hours before the real exam, followed solely by targeted gap repair.

## Writing and Communication Discipline

Apply these prose standards across all generated study pages and dialogue:
- Write with first-principles precision: every sentence must carry a concrete mechanism, citation, threshold, or structural distinction.
- Favor flowing, complete causal explanations over cryptic telegram fragments. Keep each paragraph focused on one coherent causal step (3 to 5 crisp sentences) and split chapters across separate pages so depth never turns into an intimidating wall of text.
- Keep punctuation clean: avoid excessive em-dashes and decorative quotation marks.
- Use direct causal logic: avoid empty rhetorical contrast templates that burn tokens without adding mechanism.

## Optional Companion Skill Stack

This skill works standalone and also integrates with verified open-source skills for ADHD progress cards, Feynman explanations, Socratic drilling, and atomic Anki cards. Read [references/companion-skills.md](references/companion-skills.md) for the exact stack and license boundaries. To install MIT-licensed companions safely into any workspace without vendoring third-party bloat or conflicting nested rule files, run:

```bash
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --mit-only --recommended-only --target .agents/skills
```

## Verification Checklist

Run automated checks before handing off artifacts:
- Verify zero garbled filenames and zero quarantined noise files in active directories.
- Verify extracted text counts and preserved color/semantic tags cover every syllabus chapter.
- Run syntax checks (`node --check`) on every inline `<script>` inside generated interactive HTML pages.
- Verify Anki TSV column counts (strictly 3 tab-separated columns per row, no unescaped newlines).
