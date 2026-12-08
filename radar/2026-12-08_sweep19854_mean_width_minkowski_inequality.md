# Sweep #19854 — Mean width and the Minkowski inequality for closed embedded surfaces (`arXiv:2612.11337`, Cycle #1847)

- **Date:** 2026-12-08
- **Paper:** *Mean width and the Minkowski inequality for closed embedded surfaces*, `arXiv:2612.11337` (`Differential Geometry & Geometric Inequalities (math.DG)`)
- **Contribution:** [#18358 — `contributions/2026-12-08_mean_width_minkowski_inequality/NOTE.md`](../contributions/2026-12-08_mean_width_minkowski_inequality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19884` | **Verifier SHA-256:** `391cd6a786b2df640d8f3d611957c5517b1c23d5b41272f9df85d95f79fb080f`
- **Verification:** **CLEAN PASS** — `python -W error verify_mean_width_minkowski_inequality.py` -> `CHECKS=98`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MeanWidthMinkowskiInequality.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q pi-factored round-sphere equality, Archimedes-bracketed polyhedral box Minkowski surplus, two-sphere gap 32*r1*r2, and hull comparison inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems for round-sphere Minkowski equality, strict two-sphere excess, and outward hull deficit bounds (ALL_ZERO_BAD)
