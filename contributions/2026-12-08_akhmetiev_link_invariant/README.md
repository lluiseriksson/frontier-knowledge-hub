# On Akhmetiev's Analytic Invariant of 3-Component Links (`arXiv:2612.11543`)

Pure-stdlib exact rational link-formula verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Akhmetiev's analytic 3-component link invariant `M_L` (arXiv:2612.11543):

- Full `S_3` component-permutation invariance of Theorem `cor-main`, Axiom (2) Sato–Levine specialization when `l_12 = 0`, and Borromean reduction.
- Exact denominator-12 integrality property `12 * M_L in Z` across all integer linking configurations.

## Files
- `verify_akhmetiev_link_invariant.py` — pure-stdlib zero-float link invariant verifier.
- `lean/AkhmetievLinkInvariant.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
