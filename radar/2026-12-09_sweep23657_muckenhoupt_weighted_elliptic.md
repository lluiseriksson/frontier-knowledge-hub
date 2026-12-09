# Sweep #23657 — Weighted L_p-theory for degenerate and singular elliptic equations with variably partially BMO coefficients (`arXiv:2612.10565`, Cycle #2536)

- **Date:** 2026-12-09
- **Paper:** *Weighted L_p-theory for degenerate and singular elliptic equations with variably partially BMO coefficients*, `arXiv:2612.10565` (`Weighted Elliptic PDEs, Muckenhoupt A_p Weights & Partially BMO Coefficients (math.AP)`)
- **Contribution:** [#21426 — `contributions/2026-12-09_muckenhoupt_weighted_elliptic/NOTE.md`](../contributions/2026-12-09_muckenhoupt_weighted_elliptic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23562` | **Verifier SHA-256:** `af75290ff74894924e44d52176fb691c683014b63c3162bf87758f2d51920c63`
- **Verification:** **CLEAN PASS** — `python -W error verify_muckenhoupt_weighted_elliptic.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MuckenhouptWeightedElliptic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Muckenhoupt A_p ratio, half-space weight product, and Harnack gradient-log bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including muckenhoupt_char_ge_one, weighted_ellip_coercive, and bmo_osc_nonneg (ALL_ZERO_BAD)
