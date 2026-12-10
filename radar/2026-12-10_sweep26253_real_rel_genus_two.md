# Sweep #26253 — Orbit Closures and Invariant Measures for the Real {Rel} Flow in Genus Two (`arXiv:2612.09559`, Cycle #2907)

- **Date:** 2026-12-10
- **Paper:** *Orbit Closures and Invariant Measures for the Real {Rel} Flow in Genus Two*, `arXiv:2612.09559` (`Dynamical Systems & Teichmuller Dynamics (math.DS)`)
- **Contribution:** [#23672 — `contributions/2026-12-10_real_rel_genus_two/NOTE.md`](../contributions/2026-12-10_real_rel_genus_two/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26158` | **Verifier SHA-256:** `5ce901e236272a22610e889a627a4af612caacb27175c237fe63baadfe91aa2b`
- **Verification:** **CLEAN PASS** — `python -W error verify_real_rel_genus2.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RealRelGenusTwo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Fibonacci convergent determinants +/- 1, upper-triangular parabolic torus shear, and balanced signed cocycle splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including cf_step_det_neg_flip, upper_tri_sl2_det_one, and balanced_cocycle_zero_period (ALL_ZERO_BAD)
