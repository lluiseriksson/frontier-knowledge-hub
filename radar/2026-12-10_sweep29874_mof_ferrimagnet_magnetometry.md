# Sweep #29874 — Multiscale magnetometry reveals ferrimagnetism in single-crystalline flakes of a two-dimensional metal-organic framework (`arXiv:2612.15430`, Cycle #3413)

- **Date:** 2026-12-10
- **Paper:** *Multiscale magnetometry reveals ferrimagnetism in single-crystalline flakes of a two-dimensional metal-organic framework*, `arXiv:2612.15430` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#26783 — `contributions/2026-12-10_mof_ferrimagnet_magnetometry/NOTE.md`](../contributions/2026-12-10_mof_ferrimagnet_magnetometry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29779` | **Verifier SHA-256:** `a4f066435e4d5884c724d691f1f19fb4a4e6e81ea3b280fb21fe7fa11693770a`
- **Verification:** **CLEAN PASS** — `python -W error verify_mof_ferrimagnet_magnetometry.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MofFerrimagnetMagnetometry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2D MOF ferrimagnetism suites confirming uncompensated Neel sublattice moment, edge coercivity enhancement, and SNVM Zeeman invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including anisotropy_barrier_nonneg, nv_zeeman_splitting_diff, and edge_coercivity_exceeds_bulk (ALL_ZERO_BAD)
