# Sweep #18172 — Oscillatory G-Predictability & Uniqueness (`arXiv:2612.08609`, Cycle #1500)

- **Date:** 2026-12-08
- **Paper:** *Predictability and Uniqueness of Finite-Variation Decompositions under G-Expectation*, `arXiv:2612.08609` (`Nonlinear Expectations / Stochastic Calculus (math.PR)`)
- **Contribution:** [#17000 — `contributions/2026-12-08_oscillatory_g_predictability/NOTE.md`](../contributions/2026-12-08_oscillatory_g_predictability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18202` | **Lemma ID:** `LEM-2026-12-08-333316859`
- **Verification:** **CLEAN PASS** — python -W error verify_oscillatory_g_predictability.py -> CHECKS=229/229, OVERALL: ALL PASS; lean -DwarningAsError=true OscillatoryGPredictability.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `7c587863099acf3a76ecadcb757e7a905ee2ea4964ffc8c9d15f871467cf5361`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Centered bounded oscillatory weight delta_{k,lam} cell-mean cancellation and O(1/k) kernel membership for all M_G^1 time integrals
Localized separation inequality lam*R_t^+ <= |lam*R_t - I_k| - int_J dK establishing ker(D) cap (K - K) = {0}
Uniqueness of finite-variation G-decompositions A = P + K without closure under Jordan decomposition
