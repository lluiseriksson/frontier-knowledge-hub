# Sweep #20571 — CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation (`arXiv:2612.11489`, Cycle #2119)

- **Date:** 2026-12-08
- **Paper:** *CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation*, `arXiv:2612.11489` (`Cardiac Prototype Projection & Ejection Fraction (cs.CV)`)
- **Contribution:** [#18785 — `contributions/2026-12-08_cyclepair_ef_projection_bounds/NOTE.md`](../contributions/2026-12-08_cyclepair_ef_projection_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20601` | **Verifier SHA-256:** `bf7e48a8fa05fb97f25f53f058bc41f1d87c7bf59221277de484dd141d54f0ef`
- **Verification:** **CLEAN PASS** — `python -W error verify_cyclepair_ef_projection_bounds.py` -> `CHECKS=5`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CyclePairEfProjectionBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 5 exact-Q Q^3 prototype segment projections and periodic dual-signal EF score averages
- Formalized 20 Init-only Lean 4.36.0 theorems including projNum_at_right, projNum_le_den, and perMid2_upper (ALL_ZERO_BAD)
