# Sweep #13862 — Barbieri-Viale (arXiv:2503.19751): Homological Period Regulators, Higher Cycles & Roitman Theorems (`arXiv:2503.19751`, Cycle #1195)

- **Date:** 2026-12-06
- **Paper:** *Homological periods and higher cycles*, `arXiv:2503.19751` (`math.AG`)
- **Contribution:** [#12949 — `contributions/2026-12-06_barbieri_viale_homological_periods_cycles/NOTE.md`](../contributions/2026-12-06_barbieri_viale_homological_periods_cycles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13892` | **Lemma ID:** `LEM-2026-12-06-333316554`
- **Verification:** **CLEAN PASS** — verify_barbieri_viale_homological_periods_cycles.py PASS 843/843 + BarbieriVialeHomPeriods.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `debc5477401a360e89ac116b526e92ce09cbeb5390d4027b3730b4d74ea9ec3b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked smooth equidimensional Poincare involution (j, i) <-> (2d-j, d-i) proving exact equality of homological and cohomological higher Chow indices j - 2i == 2q - p across 0 <= d <= 7.
Verified 1-motive Cartier dual lattice/torus rank symmetry (rkL, dimT) <-> (dimT, rkL) and H_1 realization dimension invariance across semiabelian Albanese configurations.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving period index duality, zero-cycle i=0 specialization, classical diagonal equivalence, and 1-motive Cartier involution.
