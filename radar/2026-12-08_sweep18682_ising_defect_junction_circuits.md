# Sweep #18682 — Sequential Quantum Circuits for Ising Defect Junctions & F-Symbols (`arXiv:2612.09797`, Cycle #1565)

- **Date:** 2026-12-08
- **Paper:** *Sequential circuits for topological defect line junctions*, `arXiv:2612.09797` (`Quantum Physics & Fusion Categories / Topological Defect Circuits (quant-ph, cond-mat.str-el, hep-th)`)
- **Contribution:** [#17415 — `contributions/2026-12-08_ising_defect_junction_circuits/NOTE.md`](../contributions/2026-12-08_ising_defect_junction_circuits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18712` | **Lemma ID:** `LEM-2026-12-08-333316924`
- **Verification:** **CLEAN PASS** — python -W error verify_ising_defect_junction_circuits.py -> CHECKS=55/55, OVERALL: ALL PASS; lean -DwarningAsError=true IsingDefectJunctionCircuits.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3825cb0394859544add3f17160fd73c33968981bf8df843ac08cefd40f7f8e66`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q(sqrt(2), i) 16x16 matrix realization of all 8 Kramers-Wannier duality-junction sequential circuits verifying unitarity and exact fusion-category algebra
Exact verification of all 16 two-sigma junction pairs, Tambara-Yamagami F-matrix relation (kappa=+1), and operator resolution toggling via psi_{sigma}
Exact conjugation dichotomy: right-handed junctions map Z_r to full string (-1)^eps Z_r eta_sigma whereas left-handed stay local (-1)^eps Z_r
