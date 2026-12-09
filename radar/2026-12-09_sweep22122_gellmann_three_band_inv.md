# Sweep #22122 — Arbitrary Rotational Symmetry and High-Order van Hove Saddles in Three-Band Models (`arXiv:2612.10983`, Cycle #2335)

- **Date:** 2026-12-09
- **Paper:** *Arbitrary Rotational Symmetry and High-Order van Hove Saddles in Three-Band Models*, `arXiv:2612.10983` (`Three-Band Gell-Mann Hamiltonians & van Hove Saddles (cond-mat.mtrl-sci, cond-mat.mes-hall)`)
- **Contribution:** [#20071 — `contributions/2026-12-09_gellmann_three_band_inv/NOTE.md`](../contributions/2026-12-09_gellmann_three_band_inv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22152` | **Verifier SHA-256:** `017b1484f0e84ab38fc69eb247ef33ebb99540e283a5e9265d8302d2d82f754f`
- **Verification:** **CLEAN PASS** — `python -W error verify_gellmann_three_band_inv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GellMannThreeBandInv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q three-band Gell-Mann Hamiltonians confirming zero trace, flux-independent real determinant, and exact SO(2) rotation invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including detH_scale, rotNorm_orthogonal, and trH2_nonneg (ALL_ZERO_BAD)
