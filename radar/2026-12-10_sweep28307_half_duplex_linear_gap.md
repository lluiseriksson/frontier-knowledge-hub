# Sweep #28307 — A Linear Separation Between Classical and Adversarial Half-Duplex Communication Complexity for Total Boolean Predicates (`arXiv:2612.08850`, Cycle #3181)

- **Date:** 2026-12-10
- **Paper:** *A Linear Separation Between Classical and Adversarial Half-Duplex Communication Complexity for Total Boolean Predicates*, `arXiv:2612.08850` (`Computational Complexity / Information Theory (cs.CC; cs.IT)`)
- **Contribution:** [#25436 — `contributions/2026-12-10_half_duplex_linear_gap/NOTE.md`](../contributions/2026-12-10_half_duplex_linear_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28212` | **Verifier SHA-256:** `e28949e9e6145334b30487e1682f0be513a7131e2d0c5505f747473104905c2f`
- **Verification:** **CLEAN PASS** — `python -W error verify_half_duplex_linear_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HalfDuplexLinearGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact communication-complexity suites confirming 17^n > 16^n multi-word separation, exact (4/5)*(5/2)^h recurrence, and zero LP primal-dual gap
- Formalized 20 Init-only Lean 4.36.0 theorems including power_seventeen_gt_sixteen, seventeen_beats_sixteen, and rectangle_lp_duality_eq (ALL_ZERO_BAD)
