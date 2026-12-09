# Sweep #21654 — Néel and Mott transitions in the two-orbital Honeycomb Hubbard Model: role of Hund's coupling and next-nearest-neighbor hopping (`arXiv:2612.11031`, Cycle #2312)

- **Date:** 2026-12-09
- **Paper:** *Néel and Mott transitions in the two-orbital Honeycomb Hubbard Model: role of Hund's coupling and next-nearest-neighbor hopping*, `arXiv:2612.11031` (`Strongly Correlated Honeycomb Lattice & Dirac Dispersion (cond-mat.str-el)`)
- **Contribution:** [#19658 — `contributions/2026-12-09_honeycomb_hubbard_dirac/NOTE.md`](../contributions/2026-12-09_honeycomb_hubbard_dirac/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21684` | **Verifier SHA-256:** `52166364b6d679f064811fbb6ddf808143e66726667740dbe8ce1fb73768b51d`
- **Verification:** **CLEAN PASS** — `python -W error verify_honeycomb_hubbard_dirac.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HoneycombHubbardDirac.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q unit-circle momentum dispersion checks confirming |f(k)|^2 = 3 + g(k) in [0, 9]
- Formalized 20 Init-only Lean 4.36.0 theorems including fSq_unit_eq_three_plus_g, gDisp_ge_neg_three, and fSq_nonneg (ALL_ZERO_BAD)
