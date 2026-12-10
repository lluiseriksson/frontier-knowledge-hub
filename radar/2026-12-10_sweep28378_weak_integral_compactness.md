# Sweep #28378 — Compactness of operators via weak-integral representations (`arXiv:2612.08647`, Cycle #3252)

- **Date:** 2026-12-10
- **Paper:** *Compactness of operators via weak-integral representations*, `arXiv:2612.08647` (`Classical & Functional Analysis (math.CA; math.FA)`)
- **Contribution:** [#25507 — `contributions/2026-12-10_weak_integral_compactness/NOTE.md`](../contributions/2026-12-10_weak_integral_compactness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28283` | **Verifier SHA-256:** `ec20f5339d3731334dfedbfe9bea093b36beb7577646c2a02ec8638961e3513f`
- **Verification:** **CLEAN PASS** — `python -W error verify_weak_integral_compactness.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeakIntegralCompactness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic/functional analysis suites confirming weak-integral representation norm domination, Bloom conjugate exponent symmetry, and BMO oscillation L1 mean 3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including bmo_zero_mean_cube, conjugate_holder_identity, and kernel_smoothness_symmetric (ALL_ZERO_BAD)
