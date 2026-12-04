# Measuring an Autonomous Issue-to-Merge Pipeline in Production: Cost, Autonomy, and What the Instrumentation Missed: Constructive Lean 4 Universal pipeline-autonomy accounting proving autonomous merges `a`, human-assisted merges `h`, and aborted runs `r` conserve total issues across grouping orders (`(a + h) + r = a + (h + r)`)

- **Original Paper:** Věnceslav Chumchal, Jakub Koněrza, Jan Kočí, [arXiv:2612.01448](https://arxiv.org/abs/2612.01448)
- **Date (UTC):** 2026-12-04T09:45:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2066fb6057e7684`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_issue2merge_auto_bnd.py`](src/verify_issue2merge_auto_bnd.py), [`lean/Issue2mergeAutoBnd.lean`](lean/Issue2mergeAutoBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Věnceslav Chumchal, Jakub Koněrza, Jan Kočí ([arXiv:2612.01448](https://arxiv.org/abs/2612.01448), *Measuring an Autonomous Issue-to-Merge Pipeline in Production: Cost, Autonomy, and What the Instrumentation Missed*) study Measuring an Autonomous Issue-to-Merge Pipeline in Production: Cost, Autonomy, and What the Instrumentation Missed.

## Our Verified Contribution

1. **Universal pipeline-autonomy accounting proving autonomous merges `a`, human-assisted merges `h`, and aborted runs `r` conserve total issues across grouping orders (`(a + h) + r = a + (h + r)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous Issue-to-Merge Production Pipeline Tri-Outcome Conservation) (Python `0/0/0`, `b2066fb6057e7684`):** exact-Q/integer verification.
