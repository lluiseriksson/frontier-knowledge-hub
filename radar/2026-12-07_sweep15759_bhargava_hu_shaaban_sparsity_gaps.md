# Sweep #15759 — Sparsity Gaps in Symmetric Polynomial Factors (`arXiv:2612.07697`, Cycle #1312)

- **Date:** 2026-12-07
- **Paper:** *On Sparsity Gaps in Symmetric Polynomial Factors*, `arXiv:2612.07697` (`cs.CC`)
- **Contribution:** [#14737 — `contributions/2026-12-07_bhargava_hu_shaaban_sparsity_gaps/NOTE.md`](../contributions/2026-12-07_bhargava_hu_shaaban_sparsity_gaps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15789` | **Lemma ID:** `LEM-2026-12-07-333316671`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`35/35` exact-Q checks, SHA-256 `b127eb59...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `b127eb59`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 35 exact rational and modular polynomial checks confirming ex:vzGK 2^n vs d^n and char-p Frobenius n vs C(n+p-2,p-1) gaps.
Confirmed Minkowski sum containment and explicit char-0 3-variable symmetric cubic factor gap (6 monomials dividing 4 monomials).
Formalized 20 zero-axiom Lean 4.36.0 theorems proving universal hypercube lattice containment, Frobenius binomial bounds, and 1-variable cyclotomic cancellation.
