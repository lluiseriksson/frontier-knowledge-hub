# The Cantorval structure of digit tiles (`arXiv:2612.11349`)

- **Cycle:** `#1848` | **Contrib:** `#18359` | **Sweep:** `#19855`
- **Opportunity ID:** `OPP-2026-12-08-19885`
- **Domain:** `Dynamical Systems & Fractal Geometry (math.DS)`
- **Python Verifier (`-W error`):** [`verify_cantorval_structure_digit_tiles.py`](./verify_cantorval_structure_digit_tiles.py) — `CHECKS=47`, `OVERALL: ALL PASS`, `CERT_SHA256=c032bd65b059c72dfcb2844d3c46f25c9b12e15d7ad91fe9088b3871381ab0b2`
- **Lean 4.36.0 Module:** [`lean/CantorvalStructureDigitTiles.lean`](./lean/CantorvalStructureDigitTiles.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves exact localization [d_min/(Q-1), d_max/(Q-1)], translation equivariance F(Q, D+p) = F(Q, D) + p/(Q-1), and unit-length interval criterion vs Cantorval gap dichotomy.

- Verified exact Q digit-tile interval localization, IFS contraction invariance, adjacent Q-consecutive abutment (zero gap, L=1), and Cantorval gap witness 1/6 for Q=3, D={0,1,3}
- Formalized 20 Init-only Lean 4.36.0 theorems for shift-invariant tile diameter, consecutive unit-diameter denominators, and IFS enclosure bounds (ALL_ZERO_BAD)
