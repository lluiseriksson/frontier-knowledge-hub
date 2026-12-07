# Sweep #15756 — Leakage Metric Between Quantum Observable Algebras (`arXiv:2612.07803`, Cycle #1309)

- **Date:** 2026-12-07
- **Paper:** *Leakage between quantum observable algebras*, `arXiv:2612.07803` (`quant-ph`)
- **Contribution:** [#14734 — `contributions/2026-12-07_zanardi_lewis_quantum_leakage_metric/NOTE.md`](../contributions/2026-12-07_zanardi_lewis_quantum_leakage_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15786` | **Lemma ID:** `LEM-2026-12-07-333316668`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`14/14` exact-Q checks, SHA-256 `6ddf4276...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `6ddf4276`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 14 exact rational checks evaluating P_A conditional expectation residuals on product and Bell MASAs inside M_4(C).
Confirmed exact MASA lower and upper bound attainments (1/2 and 3/4), block-algebra inequalities across d=4,5,6, and squared metric triangles.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving scaled MASA bounds, commutant duality symmetry, and triangle-check symmetry.
