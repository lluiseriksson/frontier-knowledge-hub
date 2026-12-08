# Sweep #19876 — Measuring Change in Income Inequality: An Axiomatic Approach with Applications to Europe and US (`arXiv:2612.11318`, Cycle #1869)

- **Date:** 2026-12-08
- **Paper:** *Measuring Change in Income Inequality: An Axiomatic Approach with Applications to Europe and US*, `arXiv:2612.11318` (`Axiomatic Economics & Inequality Metrics (econ.GN)`)
- **Contribution:** [#18380 — `contributions/2026-12-08_axiomatic_inequality_change_ratio/NOTE.md`](../contributions/2026-12-08_axiomatic_inequality_change_ratio/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19906` | **Verifier SHA-256:** `ed8be67ba260dbdee13fc0004a6c9c655e1749105af759c1a2a9c0f3803d12d0`
- **Verification:** **CLEAN PASS** — `python -W error verify_axiomatic_inequality_change_ratio.py` -> `CHECKS=18`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AxiomaticInequalityChangeRatio.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q ratio cocycles I(x,y)I(y,z)=I(x,z), scale/k-replication invariance, strict Pigou-Dalton dispersion drop, and alpha=0,1 entropy weight summation = 1
- Formalized 20 Init-only Lean 4.36.0 theorems for exact Pigou-Dalton squared-deviation identity and strict reduction delta < y - x -> drop (ALL_ZERO_BAD)
