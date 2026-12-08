# Sweep #19918 — Mixing estimates beyond Bressan's conjecture (`arXiv:2612.11075`, Cycle #1911)

- **Date:** 2026-12-08
- **Paper:** *Mixing estimates beyond Bressan's conjecture*, `arXiv:2612.11075` (`Fluid Mixing & Transport PDEs (math.AP)`)
- **Contribution:** [#18422 — `contributions/2026-12-08_bressan_mixing_beyond/NOTE.md`](../contributions/2026-12-08_bressan_mixing_beyond/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19948` | **Verifier SHA-256:** `27ebabc2ba5b35b8100f050ff1de523b09ef422d8bc05d0df216400f0132a7bb`
- **Verification:** **CLEAN PASS** — `python -W error verify_bressan_mixing_beyond.py` -> `CHECKS=67`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BressanMixingBeyond.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Frobenius row-contraction matrices |F|_F^2 in Z, Cauchy-Schwarz defect D = m - H:F >= 0, Jacobian slice invariance, and local marginal bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Frobenius row-contraction margins, tangent Jacobian symmetry, and mixing density ordering (ALL_ZERO_BAD)
