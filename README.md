# adhd-cross-domain-cram

An open-source Agent Skill for high-speed, cross-domain exam preparation engineered specifically for learners with ADHD, executive dysfunction, or working-memory impairments.

## Why Conventional Cramming Fails ADHD Brains

Standard exam advice tells a student who missed lectures to open a 100-page PDF, outline chapters for two hours straight, and memorize definitions verbatim. Under ADHD and working-memory constraints, that workflow fails at three predictable failure modes:

1. **Executive-function paralysis at startup.** Facing seven disorganized documents and a 113 MB zip archive containing 500 irrelevant files forces dozens of micro-decisions before learning even starts.
2. **Working-memory overflow on cold terminology.** Storing 60 unfamiliar domain terms as flat strings yields rapid decay and interference. Once stress rises inside a closed-book exam, flat strings vanish.
3. **Long unrewarded reading blocks.** Passive reading beyond 20 minutes produces attention drift with zero feedback signal on what actually stuck.

## Architecture: Compression, Offloading, and Short-Cycle Recall

This skill turns any coding-capable AI agent (Antigravity, Claude Code, Codex, Gemini CLI, Cursor) into a deterministic study engineering pipeline built on four mechanisms:

| Failure Mode | Engineering Countermeasure | Concrete Artifact |
| :--- | :--- | :--- |
| Disorganized archive & wrong priorities | Read-only forensic audit of char counts, image ratios, exam years, and PDF font color tags before extraction | `scripts/inspect_materials.py`, `corpus/tier1..4/`, `SKIPPED_NOISE.txt` |
| Opaque complex mechanisms & cryptic shorthand | Selective cross-domain analogies (CS, Physics/Mechanical, Finance, Medicine, Law) for non-obvious mechanisms only, written in full flowing per-chapter pages via parallel subagents | `study/chapters/ch01..chNN.html`, `references/isomorphism-mapping-guide.md` |
| Startup friction & tab sprawl | Single executive-function hub displaying one 15-minute micro-sprint at a time plus plain-text session state | `study/index.html`, `study/PROGRESS_CARD.md` |
| Rapid memory decay & attention drift | Single-card focus UI, distractor-level explanations, Web Speech audio, and 3-question Leitner re-queue | `study/04-cram-quest.html`, `study/05-anki-flashcards.tsv` |

### Example: Selective Cross-Domain Analogies (Physics / Mechanical + CS -> Health Economics)

Instead of forcing an analogy onto every definition, map only genuinely counter-intuitive multi-variable mechanisms onto intuitive home-domain primitives, while explaining straightforward definitions directly in plain prose:

- **Price & supply elasticity (Physics/Mechanical)** maps to **stiffness vs. compliance** and **system inertia**: life-saving hemodialysis ($|E_d| < 1$) behaves like a stiff steel column where large price stress causes minimal demand strain; hospital supply has low elasticity because training doctors (8+ years) and building beds give the system huge inertia with no storage accumulator.
- **Total Health Expenditure boundaries (Mechanical Control Volume)** maps to **flow vs. stock**: annual national health accounts measure the service flow rate crossing the control volume during the year, which immediately explains why warehoused drugs (stock), newly bought machine principal (counted via depreciation flow), and patient meals (non-medical energy) are excluded.
- **95% hospital bed occupancy (Mechanical Safety Factor)** maps to operating at **safety factor $SF = 1.0$**: zero slack looks maximally efficient in steady state yet guarantees brittle collapse under epidemic surge loads.
- **Supplier-induced demand & payment schemes (Control Theory / ML)** maps to **positive feedback / reward hacking** under different loss functions: FFS rewards volume, DRG rewards per-case cost cutting (creating upcoding and patient dumping risks), and capitation rewards prevention.
- **Policy DID causal inference (Physics / Signal Processing / CS)** maps to a **differential amplifier's common-mode rejection (CMRR)** and **A/B testing**: baseline pre-treatment data and a parallel control group cancel common time drift so only the net policy signal remains.

## Repository Layout

```text
adhd-cross-domain-cram/
├── SKILL.md                                # Agent trigger metadata and 5-phase protocol
├── README.md                               # Architecture overview and usage guide
├── LICENSE                                 # MIT
├── companions.json                         # Verified upstream companion skills manifest (URLs, SHAs, licenses)
├── references/
│   ├── corpus-triage-protocol.md           # Archive decoding, noise quarantine, PDF XML color parsing
│   ├── isomorphism-mapping-guide.md        # Designing faithful cross-domain mental-model tables
│   ├── adhd-ux-and-microsprint.md          # Single-card UI, 15-min sprint timing, 3-card Leitner queue
│   └── companion-skills.md                 # Companion skill roles, license hygiene, and safe installation
└── scripts/
    ├── inspect_materials.py                # Zero-dependency stdlib forensic scanner for messy course folders
    └── install_companions.py               # Safe upstream companion skill installer (validates frontmatter, strips nested AGENTS.md)
```

## Companion Skills (Clean Upstream Composition)

Instead of illegally vendoring third-party repositories or copying conflicting nested `AGENTS.md` files into your public repo, `adhd-cross-domain-cram` declares 8 verified upstream companion skills in [`companions.json`](companions.json) (including `adhd-study-coach`, `universal-exam-cram-coach`, `feynman-technique`, `feynman-skill`, `socratic-tutor`, and `flashcards`) and ships a zero-dependency installer:

```bash
# Preview the companion stack and license status (run from workspace root)
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --dry-run

# Install recommended MIT-licensed companions cleanly into .agents/skills/
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --mit-only --recommended-only --target .agents/skills
```

See [`references/companion-skills.md`](references/companion-skills.md) for the complete pinned-SHA matrix and license policy.

## Installation

Install directly from GitHub into your agent's skill discovery directory:

```bash
# Antigravity / cross-runtime workspace install
git clone https://github.com/KaishinShaw/adhd-cross-domain-cram.git .agents/skills/adhd-cross-domain-cram

# Or via the Agent Skills CLI
npx skills add KaishinShaw/adhd-cross-domain-cram
```

Supported skill paths:
- **Antigravity (workspace)**: `.agents/skills/adhd-cross-domain-cram/`
- **Antigravity (global)**: `~/.gemini/config/skills/adhd-cross-domain-cram/`
- **Claude Code / Codex / Gemini CLI**: `.claude/skills/adhd-cross-domain-cram/` or `~/.agents/skills/adhd-cross-domain-cram/`

## Quick Start

1. Drop your raw course materials (slides, PDFs, Word notes, zip archives, past exams) into a workspace directory.
2. Run the read-only forensic audit first:
   ```bash
   python3 .agents/skills/adhd-cross-domain-cram/scripts/inspect_materials.py .
   ```
3. Tell your agent your exam time, confirmed question types, home discipline, and ADHD/memory constraints. The agent will verify material signal strength, build the tiered corpus and offline micro-sprint suite, and guide you through single-question Socratic drills.

## Engineering Trade-offs

- **Zero pip dependencies for triage.** Course machines often lack Python package managers or throw wheel errors under deadline pressure. All inspection and color extraction rely strictly on Python stdlib plus common OS utilities (`pdftohtml`, `pdftotext`, `libreoffice`).
- **Web NotebookLM over unofficial CLI wrappers.** Under a 24-hour clock, debugging cookie auth for reverse-engineered APIs burns focus. Exporting a clean 10-file `notebooklm_pack/` folder lets the learner drag files into the official web interface in 30 seconds and generate passive audio overviews for meal and commute breaks.
- **Hard 7-hour sleep boundary.** When lead time exceeds 18 hours, skipping sleep degrades working-memory retrieval more severely in ADHD learners than in neurotypical peers. The schedule treats sleep as a non-negotiable consolidation stage.

## License

MIT
