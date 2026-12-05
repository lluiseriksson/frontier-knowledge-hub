# Sweep #8363 — Representation-Independent Second-Moment Barrier for Cyclic Forrelation (`arXiv:2611.35630`, Cycle #583)

- **Date:** 2026-12-05
- **Paper:** *A Representation-Independent Second-Moment Barrier for Nonadaptive Cyclic-Forrelation Estimators*, `arXiv:2611.35630` (`quant-ph / Quantum Query Complexity & Fourier Analysis`)
- **Contribution:** [#8079 — `contributions/2026-12-05_cyclic_forrelation_second_moment_barrier/NOTE.md`](../contributions/2026-12-05_cyclic_forrelation_second_moment_barrier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8393` | **Lemma ID:** `LEM-2026-12-05-333315942`
- **Verification:** **CLEAN PASS** — 54/54 exact checks passed (`CS_CHECKS=8`, `ODD_TAIL_CHECKS=42`, `T6_T7_CHECKS=4`) (SHA-256 `0d98f91593caffbc710013747775b72dddda7d58e75fa7837b871f6b0e8e4d6a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact rational weighted Cauchy-Schwarz barrier, odd-cycle exponent gap `(2m-1) - (2m+1)*(1 - 1/m) = 1/m` (`N^{3/5}` vs `N^{1/2}` at `k=5`), and `T_6 / T_7` subspace traces (`TOTAL_CHECKS=54`).
- Verified 20 zero-axiom constructive Lean 4.36 theorems (`CyclicForrelationSecondMomentBarrier`) proving weighted Cauchy-Schwarz from scratch without `Classical.choice` or `Quot.sound`.
