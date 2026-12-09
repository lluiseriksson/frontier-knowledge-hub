# Sweep #24247 — A counterexample to a conjecture on the global exponential stability of linear-threshold networks (`arXiv:2612.10134`, Cycle #2681)

- **Date:** 2026-12-09
- **Paper:** *A counterexample to a conjecture on the global exponential stability of linear-threshold networks*, `arXiv:2612.10134` (`Systems & Control, Linear-Threshold Networks & Dynamical Counterexamples (eess.SY, math.DS, math.OC)`)
- **Contribution:** [#21916 — `contributions/2026-12-09_ltn_stability_counterexample/NOTE.md`](../contributions/2026-12-09_ltn_stability_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24152` | **Verifier SHA-256:** `a79742f89105c5a904982bb541f5273190dea775d231bed20750b2f8c5d7f6ff`
- **Verification:** **CLEAN PASS** — `python -W error verify_ltn_stability_counterexample.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LtnStabilityCounterexample.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q linear algebra checks: det(W) = -404681/4000, all 7 principal minors of I - W > 0, and exact equilibrium W x* + d = x*
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_clip_in_range, hurwitz_neg_identity_shift, and imw_diag_pos_of_lt_one (ALL_ZERO_BAD)
