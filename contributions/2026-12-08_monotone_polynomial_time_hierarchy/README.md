# The Monotone Polynomial-Time Hierarchy (`arXiv:2612.11558`)

Pure-stdlib exact Boolean circuit/predicate verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of the monotone polynomial-time hierarchy `mPH` via `diamond`-quantifier operators (arXiv:2612.11558):

- Exact dualization map `diamond(w)` length doubling `|diamond(w)| = 2|w|`, constant Hamming weight antichain invariant `hw(diamond(w)) = |w|`, and monotone order predicates `chi_<=`, `chi_</=`.
- Verification of `exists . posP = posP`, `mcoNP = forall^diamond . posP`, and `mSigma_2` alternation normal forms.

## Files
- `verify_monotone_polynomial_time_hierarchy.py` — pure-stdlib zero-float Boolean hierarchy verifier.
- `lean/MonotonePolynomialTimeHierarchy.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
