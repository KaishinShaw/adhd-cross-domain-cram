# Companion Open-Source Skills Ecosystem

`adhd-cross-domain-cram` is a standalone core protocol, and it also composes cleanly with specialized open-source Agent Skills covering ADHD progress tracking, Feynman explanations, Socratic questioning, and atomic Anki cards.

To respect upstream licenses and avoid vendoring third-party code bloat into a public fork, companion skills are declared in [`../companions.json`](../companions.json) and fetched directly from their upstream GitHub repositories via [`../scripts/install_companions.py`](../scripts/install_companions.py).

## Companion Stack Matrix

| Skill | Upstream Repository (Pinned SHA) | Upstream License | Exact Role in the 24h Pipeline |
| :--- | :--- | :--- | :--- |
| `adhd-study-coach` | `itsAalaa7/adhd-study-coach` (`eec0489`) | MIT | Micro-chunk teaching and plain-text `PROGRESS_CARD.md` state continuity |
| `universal-exam-cram-coach` | `ZeKaiNie/universal-examprep-skill` (`5a9e16c`) | MIT | Citation-checked exam tutoring, variant drilling, and mistake logging |
| `feynman-technique` | `guicortei/feynman-technique` (`7905e9b`) | MIT | Mechanism-before-terminology explanations with strict single-analogy limits |
| `feynman-skill` | `alchaincyf/feynman-skill` (`7e88fc4`) | MIT | Chinese Feynman diagnostic checks against superficial term memorization |
| `socratic-tutor` | `janestreet/agent_skills` (`45a7e47`) | MIT | Single-question anti-spoiler quizzing with 0-to-5 mastery tracking |
| `claude-code-adhd-skills` | `Citability/claude-code-adhd-skills` (`6703cac`) | MIT | Executive-function support (`librarian`, `mirror`, `standing`) |
| `flashcards` | `jalliet/flashcards` (`cd2d44c`) | Unspecified (pull from upstream only) | Cognitive-load atomic Anki TSV card design |
| `study-skill` | `mordor-forge/study-skill` (`4a2ae45`) | Unspecified (pull from upstream only) | FSRS spaced-repetition and ADHD-aware session patterns |

## Automated Safe Installation

Preview what will be installed (dry-run):

```bash
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --dry-run
```

Install only MIT-licensed recommended companions into the current workspace's `.agents/skills/`:

```bash
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --mit-only --recommended-only --target .agents/skills
```

Install the complete companion stack (fetching directly from upstream repos):

```bash
python3 .agents/skills/adhd-cross-domain-cram/scripts/install_companions.py --target .agents/skills
```

## Safety Guards Enforced by the Installer

1. **Frontmatter validation:** Rejects upstream compatibility stubs missing valid YAML `---` frontmatter with `name` and `description` keys (preventing IDE skill-loader errors).
2. **Rule-file isolation:** Strips nested `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` files from copied skill subfolders so third-party repo instructions never override the learner's workspace rules.
3. **License preservation:** Copies root `LICENSE` / `LICENSE.md` from MIT upstream repos into each extracted skill folder automatically.
4. **Redistribution hygiene:** Supports `--mit-only` and prints clear warnings for repositories with unspecified licenses so maintainers never accidentally commit unlicensed third-party files into public forks.
