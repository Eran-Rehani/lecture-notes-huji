# Lecture-summary improvement plan — 2026-11-02

Approved design document for the next revision of the 77972 lecture summaries.
Intended final home: course folder root
(`77972 Physical Models of biological systems/LECTURE_SUMMARY_IMPROVEMENT_PLAN_2026-11-02.md`).

## Goal

Improve the existing lecture summaries for Lec00–Lec02 — **both the English
(`Lecture_Summaries/`, pdfLaTeX) and Hebrew (`Hebrew_Summaries/`, XeLaTeX)
editions** — using the source material already present in this course folder,
guided by the relevant agent skills.

## Current state (why this is an improvement pass, not a rebuild)

The English chapters (Lec00 50 ln, Lec01 366 ln, Lec02 956 ln) are mature and
independently reviewed (`COVERAGE_REVIEW_2026-10-23.md`), with sourced figures,
flagged transcript errors and verified derivations. The Hebrew chapters were
separately audited and corrected (`AUDIT_HEBREW_SUMMARIES.md`). A wholesale
rewrite would risk discarding audited content, so the plan is targeted.

## Decisions taken (2026-11-02)

| Decision | Choice |
|---|---|
| File set | Both English and Hebrew |
| Priorities | All five: completeness vs sources, readability/exam structure, de-AI style, pedagogical callouts, exam/homework integration |
| Edit strength | **Moderate** — reorganise where it helps, preserve all verified content |
| New material | Fold in **selectively**, only where it clearly improves a concept |
| Sequencing | Approve this plan, then execute all three chapters, then verify |
| New lectures | None — scope stays Lec00–Lec02 |

## Non-goals

- No new lecture summaries (Lec03–Lec13 are out of scope for now).
- No modification of any original transcript or primary PDF.
- No commit or push without an explicit instruction.
- No replacement of verified derivations, citations or labels.

## Approaches considered

- **A — Full rewrite from scratch.** Rejected: risks losing audited, verified content.
- **B — Targeted moderate improvement (chosen).** Fix, restructure where helpful,
  add selective exam/pedagogical material, polish prose. Preserves verified content.
- **C — Minimal surgical polish.** Rejected: the user authorised restructuring and
  wants new material folded in.

## Phases

### Phase 0 — Baseline and safety (read-only)
- Record SHA-256 of all target `.tex`, both `main.pdf` files and the style files.
- Capture `git status --short` and `git diff --check`.
- Confirm no transcript or primary PDF has changed.

### Phase 1 — Source detection and gap matrix
For each chapter, map every section to its evidence and list findings:
- Sources: `models-notes-2026.pdf` (+ `LLM_Ready` chunks), Nelson, `PMBS-HW2026.pdf`
  (+ solutions), syllabus, current transcripts **and the newer `Transcriptions/`
  Panopto / local-large-v3 sets (Oct 23–26)**, `Course_Investigation/01–02`,
  `teach_workspace` PCK diagnoses.
- Output: a per-chapter findings list (omissions, errors, stale wording, missing
  exam material, pedagogical gaps, AI-style issues).

### Phase 2 — Skill-guided rewrite (per chapter: English, then Hebrew parity)
Routing order, per `latex-paper-en`:
1. `compile` diagnostics (clear the 5.5pt bold-math substitution warnings).
2. `figures` / `tables` / `caption` review.
3. `grammar` / `sentences` / `deai` / `claim-forward`.
4. `logic`.
5. `section-writing` / `expression`.
Then:
- `knowledge-synthesis` to fold in homework, transcript corrections, CI open
  questions and PCK misconceptions **with attribution and confidence**.
- `latex-polish` for prose intensity; `stop-slop` / `humanizer` for AI tells.
- Add selective pedagogical callouts (misconception / pitfall / intuition) drawn
  from `teach_workspace`.
- Tie worked examples to the real `PMBS-HW2026` problems (HW 1.1–1.2, 2.1–2.4).
- New visuals only where they earn their place (`excalidraw-diagram-generator`).
- Apply the equivalent changes to the Hebrew chapter, preserving its XeLaTeX
  style and terminology conventions.

### Phase 3 — Verification and report
- English: pdfLaTeX twice until references stabilise; inspect equations, figures,
  layout, references; confirm no overfull boxes and no missing-character warnings.
- Hebrew: XeLaTeX twice; inspect affected equations, table, figures and captions.
- `git status --short` / `git diff --check`; confirm transcripts and primary PDFs
  untouched.
- Report changes, verification evidence and residual uncertainty.

## Per-chapter worklist (hypotheses to confirm in Phase 1)

**Lec00 — Introduction**
- Add a short "common pitfalls" callout: steady state ≠ equilibrium; κ governs
  both the steady level *and* the relaxation speed.
- Consider promoting the existing Excalidraw leaky-container schematic to a figure.
- Light prose/de-AI pass.

**Lec01 — Modelling and HIV dynamics**
- Integrate HW 1.1–1.2 (productive compartments / two-phase decline) with the
  existing biphasic limitation.
- Cross-check residual ASR slips against the newer transcripts.
- Pedagogical callouts: steady ≠ no turnover; the shoulder is algebraic
  cancellation, not a slow phase; viral load gives only the unordered rate pair.
- Subsectioning and takeaway polish.

**Lec02 — Cell kinetics and information**
- Integrate HW 2.1–2.4 and the `Course_Investigation/02` open questions.
- Correction pass against the Panopto / local-large-v3 transcripts.
- Pedagogical callouts: snapshots not a movie; peak time constrains d, not k;
  KL is directional, not a distance.
- Largest readability win: tighter subsections and one-line takeaways.

**Hebrew parity** — same changes, translated and adapted to the XeLaTeX style.

## Guards (do not regress audited corrections)

- The equal-rate limit keeps the shoulder (contra a transcript claim).
- Distinguish the infection coefficient ε from the infectious fraction ε′.
- 10 % binary error ⇒ H = 0.469 bits, MI = 0.531 bits (not 0.43).
- The slow-tail validity condition is `(k_s/k_f) e^{−(k_f−k_s)t} ≪ 1`.
- Total label `n_D D`, not mean label `D`, is the conserved quantity.
- Preserve metadata comment headers; add a revision date.

## Skills used

`latex-paper-en` (lead), `latex-polish`, `stop-slop`, `humanizer`,
`knowledge-synthesis`, `pedagogical-content-knowledge-developer` (inputs already
built), `latex-build-loop` / `latex-rescue`, `excalidraw-diagram-generator`,
`education-skills`, `animation-principles-teaching-others`, `paper-read`,
`lean-ctx`.

## Done when

Both editions are improved, both masters compile with resolved references and no
missing-character warnings, no original transcript or primary PDF is altered,
`git diff --check` passes, and the changes, verification evidence and remaining
uncertainty are reported.
