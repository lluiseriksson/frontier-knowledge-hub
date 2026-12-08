# Sweep #19855 — The Cantorval structure of digit tiles (`arXiv:2612.11349`, Cycle #1848)

- **Date:** 2026-12-08
- **Paper:** *The Cantorval structure of digit tiles*, `arXiv:2612.11349` (`Dynamical Systems & Fractal Geometry (math.DS)`)
- **Contribution:** [#18359 — `contributions/2026-12-08_cantorval_structure_digit_tiles/NOTE.md`](../contributions/2026-12-08_cantorval_structure_digit_tiles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19885` | **Verifier SHA-256:** `c032bd65b059c72dfcb2844d3c46f25c9b12e15d7ad91fe9088b3871381ab0b2`
- **Verification:** **CLEAN PASS** — `python -W error verify_cantorval_structure_digit_tiles.py` -> `CHECKS=47`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CantorvalStructureDigitTiles.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q digit-tile interval localization, IFS contraction invariance, adjacent Q-consecutive abutment (zero gap, L=1), and Cantorval gap witness 1/6 for Q=3, D={0,1,3}
- Formalized 20 Init-only Lean 4.36.0 theorems for shift-invariant tile diameter, consecutive unit-diameter denominators, and IFS enclosure bounds (ALL_ZERO_BAD)
