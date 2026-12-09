# Néel and Mott transitions in the two-orbital Honeycomb Hubbard Model: role of Hund's coupling and next-nearest-neighbor hopping (`arXiv:2612.11031`)

- **Cycle:** `#2312` | **Contrib:** `#19658` | **Sweep:** `#21654`
- **Opportunity ID:** `OPP-2026-12-09-21684`
- **Domain:** `Strongly Correlated Honeycomb Lattice & Dirac Dispersion (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_honeycomb_hubbard_dirac.py`](./verify_honeycomb_hubbard_dirac.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=52166364b6d679f064811fbb6ddf808143e66726667740dbe8ce1fb73768b51d`
- **Lean 4.36.0 Module:** [`lean/HoneycombHubbardDirac.lean`](./lean/HoneycombHubbardDirac.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact honeycomb hopping dispersion identity |f(k)|^2 = 3 + g(k) with g(k) >= -3 and Dirac bandwidth envelope.

- Verified 3 exact-Q unit-circle momentum dispersion checks confirming |f(k)|^2 = 3 + g(k) in [0, 9]
- Formalized 20 Init-only Lean 4.36.0 theorems including fSq_unit_eq_three_plus_g, gDisp_ge_neg_three, and fSq_nonneg (ALL_ZERO_BAD)
