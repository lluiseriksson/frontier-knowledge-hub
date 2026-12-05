# Sweep #6082 — Fast Subspace Zeta/Mobius Transforms, Span Convolution And Grassmann Kernels (`arXiv:2611.13134`, Cycle #452)

- **Date:** 2026-12-05
- **Paper:** *A Fast Algorithm for Subspace Convolution*, `arXiv:2611.13134` (`cs.DS`)
- **Contribution:** [#5906 — `contributions/2026-12-05_subspace_convolution/NOTE.md`](../contributions/2026-12-05_subspace_convolution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6107` | **Lemma ID:** `LEM-2026-12-05-333315812`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `65a7c77c95e59db2716ea8b886f034c26f1879ad21a1c0351ee778370ebbb899`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated all 16 subspaces of F_2^3 and 67 of F_2^4, verifying exact integer Zeta/Mobius inversion and entry-by-entry equality between direct Zeta and Theorem 1's hyperplane-cut coset Fourier transform.
Confirmed span convolution Z_3(f*g) = (Z_3 f)(Z_3 g), exact-span Mobius subset counting across all 32 subsets, and Grassmann J_2(4,2) 35-vertex kernel multiplication via c = [1/4, 1/4, 0] in exact Q.
Certified Goldman-Rota cutoff recurrences, budget-slack nonnegativity for q=2,3,5, cyclotomic ring orthogonality mod (1+t+...+t^(p-1)), and 20 zero-axiom Lean 4.36.0 theorems reaching 8,000 verified theorems.
