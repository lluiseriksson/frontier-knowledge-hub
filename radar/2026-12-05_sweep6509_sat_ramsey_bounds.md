# Sweep #6509 — Multicolour Ramsey Lower Bounds via SAT-Solvers (`arXiv:2203.13476`, Cycle #477)

- **Date:** 2026-12-05
- **Paper:** *Improved Lower Bounds for Multicolour Ramsey Numbers using SAT-Solvers*, `arXiv:2203.13476` (`math.CO / cs.LO`)
- **Contribution:** [#6296 — `contributions/2026-12-05_sat_ramsey_bounds/NOTE.md`](../contributions/2026-12-05_sat_ramsey_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6534` | **Lemma ID:** `LEM-2026-12-05-333315837`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `8eafe4d5952231e70085ce2d5424260a4bb4cee2eb9602bf92c06299f45a116f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Explicitly constructed Kalbfleisch Paley Q_101 cyclic graph and proved omega=5 (K_6-free) plus Rowley 2021 SAT template advantage (23,501 vs 20,201 in 4-color K_6 compounding).
Verified XXER quadrupling proofs for R_3(9)>=15,041 (16*940+1) and the Nov 2026 corrected R_3(8)>=6,534 (9*202+7*673+4+1).
Identified exact author erratum at NDSATT5.tex:273 (writing sqrt(1428)=9.919 instead of cbrt(976)=9.919...) and proved 20 zero-axiom Lean 4.36.0 theorems.
