# Sweep #16718 — Fitting Euclidean Distances with Minimum Disagreements (`arXiv:2612.07493`, Cycle #1381)

- **Date:** 2026-12-07
- **Paper:** *Fitting Euclidean Distances with Minimum Disagreements*, `arXiv:2612.07493` (`cs.CG/cs.DS`)
- **Contribution:** [#15641 — `contributions/2026-12-07_euclidean_distances_min_disagreements/NOTE.md`](../contributions/2026-12-07_euclidean_distances_min_disagreements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16748` | **Lemma ID:** `LEM-2026-12-07-333316740`
- **Verification:** **CLEAN PASS** — 58/58 exact rational reflection, EMVD triangle obstruction & controlled drop checks pass (SHA-256 `38576717408bf4c624b2e57a50a6972651b604467bac942c2248ddb4c4668efb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Lemma lem:reflection in exact Q^2, Q^3, and Q^4 arithmetic: orthogonal bisector reflections preserve A_W pointwise and all pairwise squared Euclidean distances.
- Verified explicit integer triangle-obstruction EMVD disagreement instances and exact minimum edge-drop budgets under Lemma l:controlled.
- Proved 20 zero-axiom constructive Lean 4.36.0 theorems covering squared distance symmetry, reflection isometry, and EMVD drop monotonicity.
