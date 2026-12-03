# Generators and Relations for Higher Zhu Subspaces O_n^o(V): Constructive Lean 4 Change-of-Basis Closed Forms, Formal Laurent IBP & Zero-Axiom r=3,4 Cert

- **Original Paper:** Nathan Vander Werf, [arXiv:2612.00964](https://arxiv.org/abs/2612.00964)
- **Date (UTC):** 2026-12-03T00:52:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`349e5946bcb57a9e`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_higher_zhu_change_of_basis.py`](src/verify_higher_zhu_change_of_basis.py), [`lean/HigherZhuChangeOfBasis.lean`](lean/HigherZhuChangeOfBasis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nathan Vander Werf ([arXiv:2612.00964](https://arxiv.org/abs/2612.00964), *Generators and relations for `O_n^o(V)`*) derives the exact alternating-binomial change-of-basis formula `Lemma lem:ur1-Rmk-change-of-basis` (`eq:ur1-Rmk-in-u-Rmk`) expanding `(u_{-r} 1) R^n_{m,k} v` into `u R^n_{m',k} v` via formal Laurent-series residue integration by parts.

## Our Verified Contribution

1. **Constructive Closed Forms, Formal Laurent IBP & Zero-Axiom `r = 3, 4` Cert (Lean 4):** Proves for ALL `W, n, m, k : Nat` the exact `r = 1` identity (`C = 1`, zero axioms), the universal top-shift leading coefficient `C(..., r, r-1) = C(m + 2n + r, r - 1)` for ALL `r >= 1`, both exact `r = 2` closed forms (`d = 0, 1`), the formal Laurent-series residue IBP identity (`a*(q*b) + (p*a)*b = 0` when `p + q = 0`), AND certifies `eq:ur1-Rmk-in-u-Rmk` at `r = 3, 4` against direct derivative-residue expansion with **ZERO axioms (`[]`)**!
2. **432-Identity Exact Formal Laurent-Kernel IBP Audit (Python `0/0/0`):** Verifies `432` exact Laurent-series kernel IBP identities matching Vander Werf's closed-form binomial coefficients up to `r = 6`.
