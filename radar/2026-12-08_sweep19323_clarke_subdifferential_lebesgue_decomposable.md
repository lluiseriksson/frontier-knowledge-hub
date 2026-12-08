# Sweep #19323 — Decomposability of Clarke's Subdifferential of Integral Functionals on Lebesgue Spaces (`arXiv:2612.11621`, Cycle #1761)

- **Date:** 2026-12-08
- **Paper:** *Decomposability of Clarke's Subdifferential of Integral Functionals on Lebesgue Spaces*, `arXiv:2612.11621` (`Variational Analysis & Functional Spaces (math.FA, math.OC)`)
- **Contribution:** [#17932 — `contributions/2026-12-08_clarke_subdifferential_lebesgue_decomposable/NOTE.md`](../contributions/2026-12-08_clarke_subdifferential_lebesgue_decomposable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19353` | **Verifier SHA-256:** `6732114354cf9b2b6c2b1b4ffb467efdbcdcf6a8f40884773e151d978614f315`
- **Verification:** **CLEAN PASS** — `python -W error verify_clarke_subdifferential_lebesgue_decomposable.py` -> `CHECKS=15`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClarkeSubdifferentialLebesgueDecomposable.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational Giner truncation identity min(rk, r0) = rk - (rk - r0)_+ and L^1 convergence identity ||rk - r0||_1 = (ck - c0) + 2 ||(r0 - rk)_+||_1
- Checked Holder conjugate exponent duality 1/p + 1/p' = 1 and orthogonal nonexpansive indicator projections P_B + P_{T\B} = Id
- Formalized 20 Init-only Lean 4.36.0 theorems for positive-part bounds, Giner's |a| = a + 2(-a)_+ identity, min rearrangement, and projection norms (ALL_ZERO_BAD)
