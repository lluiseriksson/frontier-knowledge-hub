# Sweep #23733 — Signed precision graphs and diminishing returns of Gaussian measurements (`arXiv:2612.10331`, Cycle #2612)

- **Date:** 2026-12-09
- **Paper:** *Signed precision graphs and diminishing returns of Gaussian measurements*, `arXiv:2612.10331` (`Statistics Theory, Information Theory & Probability (math.ST, cs.IT, math.NA, math.PR)`)
- **Contribution:** [#21502 — `contributions/2026-12-09_signed_precision_diminishing_returns/NOTE.md`](../contributions/2026-12-09_signed_precision_diminishing_returns/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23638` | **Verifier SHA-256:** `9d4d85644bfb90ed288081f0a9d6ed8c510c14ae0c08253d5865e6c155695d63`
- **Verification:** **CLEAN PASS** — `python -W error verify_signed_precision_diminishing_returns.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SignedPrecisionDiminishingReturns.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 Schur submodularity contrast (7/132), relative diagonal dominance margin (delta=1/2), and noisy precision diminishing returns checks
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_contrast_num, margin_implies_diag_dom, and noisy_marg_monotone_denom (ALL_ZERO_BAD)
