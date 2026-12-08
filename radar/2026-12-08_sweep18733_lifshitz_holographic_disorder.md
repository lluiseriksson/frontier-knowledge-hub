# Sweep #18733 — 5D z=2 Lifshitz BF Bounds, Asymptotic Pairing Kernels & Finite-Momentum Screening Sandwich (`arXiv:2612.09725`, Cycle #1616)

- **Date:** 2026-12-08
- **Paper:** *Screened disorder and the superconducting onset in Lifshitz holography*, `arXiv:2612.09725` (`Holographic Condensed Matter, AdS/CMT & Disordered Superconductivity (hep-th, cond-mat.supr-con)`)
- **Contribution:** [#17466 — `contributions/2026-12-08_lifshitz_holographic_disorder/NOTE.md`](../contributions/2026-12-08_lifshitz_holographic_disorder/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18763` | **Lemma ID:** `LEM-2026-12-08-333316975`
- **Verification:** **CLEAN PASS** — python -W error verify_lifshitz_holographic_disorder.py -> CHECKS=44/44, OVERALL: ALL PASS; lean -DwarningAsError=true LifshitzHolographicDisorder.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `33efcb1454279bfbc0df809a60fc1704e4dd4469c1734fdd034b841c1c119bb0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q conformal-weight verification Delta*(Delta - 5) = m_Psi^2 above the 5D z=2 Lifshitz BF bound m_BF^2 = -25/4 for Delta = 3 (m^2 = -6), Delta = 7/2 (m^2 = -21/4), and neutral X (Delta = 5)
Exact rational exponential-moment proof verifying UV overlap asymptotics N_3(s) ~ 7/(4s) and N_{7/2}(s) ~ 25/(12s^2), governing the n^{-1/6} -> n^{-1/3} / n^{-1/2} -> n^{-2/3} crossover
Exact variational finite-momentum Thomas-Fermi sandwich bound (1+eps)^{-2} <= I_full / I_TF <= 1 verified pointwise and across all Table 1 high-density regimes (b_0 = 10^3..10^6, error dropping 3.42% -> 0.33%)
