# Sweep #15760 — Neumann Eigenvalue Ratio Maximisers on Metric Trees (`arXiv:2612.07681`, Cycle #1313)

- **Date:** 2026-12-07
- **Paper:** *Maximisers for the ratio of the first two non-trivial eigenvalues of the Neumann Laplacian on metric trees*, `arXiv:2612.07681` (`math.SP`)
- **Contribution:** [#14738 — `contributions/2026-12-07_harrell_maltsev_osman_neumann_trees/NOTE.md`](../contributions/2026-12-07_harrell_maltsev_osman_neumann_trees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15790` | **Lemma ID:** `LEM-2026-12-07-333316672`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`110/110` exact-Q checks, SHA-256 `6ec75488...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `6ec75488`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 110 exact rational checks solving the balanced double star Kirchhoff secular determinant identically to 0 for M = 5..30.
Confirmed exact odd/even parity rational formulas and Jensen convexity mean gaps behind Lemma lem:length.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving the universal odd-M algebraic Kirchhoff identity, even-M tables, and leaf-partition lower bounds.
