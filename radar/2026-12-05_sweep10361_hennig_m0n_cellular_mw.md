# Sweep #10361 — Morel-Sawant Cellular Stratification and Milnor-Witt Rost-Schmid Cohomology of Mbar_{0,n} (`arXiv:2606.21272`, Cycle #809)

- **Date:** 2026-12-05
- **Paper:** *A cellular (co)homology computation for Mbar_{0,n}*, `arXiv:2606.21272` (`Motivic Homotopy Theory, Moduli of Curves & Milnor-Witt Cohomology`)
- **Contribution:** [#9899 — `contributions/2026-12-05_hennig_m0n_cellular_mw/NOTE.md`](../contributions/2026-12-05_hennig_m0n_cellular_mw/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10391` | **Lemma ID:** `LEM-2026-12-05-333316168`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hennig_m0n_cellular_mw.py`, `-W error`, 67 exact Mbar_{0,n}-divisor/recursive-split/dimension checks, sha256 `388fda72855950a6c80007f5f189304d8b0e8eb8d985f6a5da5681f61e308038`) + Lean 4.36.0 (`HennigM0nCellularMW.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `388fda72855950a6c80007f5f189304d8b0e8eb8d985f6a5da5681f61e308038`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cohomologically trivial hyperplane strata: replaces affine CW cells with Nit-acyclic open complements like M_{0,n} inside Mbar_{0,n}.
- Bypassing the P^n projective bundle failure: lifts Keel's Chow presentation to Milnor-Witt cohomology without needing P^n bundle formulas.
- Arithmetic & real enumerative reach: bridges GW(k)-valued Milnor-Witt invariants and 2-torsion singular cohomology of Mbar_{0,n}(R).
