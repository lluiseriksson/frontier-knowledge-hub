# Sweep #15305 — Real Cycle Class Map in Low Dimensions (`arXiv:2405.14348`, Cycle #1303)

- **Date:** 2026-12-07
- **Paper:** *A few computations about the real cycle class map in low dimensions*, `arXiv:2405.14348` (`math.KT`)
- **Contribution:** [#14307 — `contributions/2026-12-07_hornbostel_real_cycle_class_map/NOTE.md`](../contributions/2026-12-07_hornbostel_real_cycle_class_map/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15335` | **Lemma ID:** `LEM-2026-12-07-333316662`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`119/119` exact-Q checks, SHA-256 `4cd3ccd6...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `4cd3ccd6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 119 exact F_2 subspace & Z/2Z reduction checks across dimensions m=1..4 confirming even-class algebraicity and 2^{m-k} 2-torsion cokernels.
Checked explicit cohomology surjectivity criteria on RP^2, M-curve elliptic curves, punctured A^2 - {0}, Enriques, and K3 surfaces.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving the abstract diagram-chase exactness lemma, F_2 cancellation laws, and 2-torsion subspace counts.
