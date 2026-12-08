# Mean width and the Minkowski inequality for closed embedded surfaces (`arXiv:2612.11337`)

- **Cycle:** `#1847` | **Contrib:** `#18358` | **Sweep:** `#19854`
- **Opportunity ID:** `OPP-2026-12-08-19884`
- **Domain:** `Differential Geometry & Geometric Inequalities (math.DG)`
- **Python Verifier (`-W error`):** [`verify_mean_width_minkowski_inequality.py`](./verify_mean_width_minkowski_inequality.py) — `CHECKS=98`, `OVERALL: ALL PASS`, `CERT_SHA256=391cd6a786b2df640d8f3d611957c5517b1c23d5b41272f9df85d95f79fb080f`
- **Lean 4.36.0 Module:** [`lean/MeanWidthMinkowskiInequality.lean`](./lean/MeanWidthMinkowskiInequality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves sharp Minkowski inequality int_Sigma |H| dmu >= sqrt(4 pi |Sigma|) with round-sphere equality and hull-comparison deficit lower bound W(K)^2 - 4 pi P(K).

- Verified exact Q pi-factored round-sphere equality, Archimedes-bracketed polyhedral box Minkowski surplus, two-sphere gap 32*r1*r2, and hull comparison inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems for round-sphere Minkowski equality, strict two-sphere excess, and outward hull deficit bounds (ALL_ZERO_BAD)
