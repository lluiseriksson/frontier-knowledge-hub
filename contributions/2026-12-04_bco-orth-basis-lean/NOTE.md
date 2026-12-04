# Efficient Bandit Convex Optimization on the Euclidean Ball via Shared Orthogonal Basis Maintenance: Constructive Lean 4 Universal Orthogonal-Basis Pythagoras Identity proving applying a `(3,4,5)` scaled orthogonal basis transform `(3x - 4y, 4x + 3y)` over `Int` exactly scales Euclidean norm squared by `25`: `(3*x - 4*y)*(3*x - 4*y) + (4*x + 3*y)*(4*x + 3*y) = 25 * (x*x + y*y)`

- **Original Paper:** Linzhe He, Lijun Zhang, [arXiv:2612.04942](https://arxiv.org/abs/2612.04942)
- **Date (UTC):** 2026-12-04T18:59:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3047885b0e3c614`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bco_orth_basis.py`](src/verify_bco_orth_basis.py), [`lean/BcoOrthBasis.lean`](lean/BcoOrthBasis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linzhe He, Lijun Zhang ([arXiv:2612.04942](https://arxiv.org/abs/2612.04942), *Efficient Bandit Convex Optimization on the Euclidean Ball via Shared Orthogonal Basis Maintenance*) study Efficient Bandit Convex Optimization on the Euclidean Ball via Shared Orthogonal Basis Maintenance.

## Our Verified Contribution

1. **Universal Orthogonal-Basis Pythagoras Identity proving applying a `(3,4,5)` scaled orthogonal basis transform `(3x - 4y, 4x + 3y)` over `Int` exactly scales Euclidean norm squared by `25`: `(3*x - 4*y)*(3*x - 4*y) + (4*x + 3*y)*(4*x + 3*y) = 25 * (x*x + y*y)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bandit Convex Optimization Shared Orthogonal-Basis Norm-Preservation Identity) (Python `0/0/0`, `f3047885b0e3c614`):** exact-Q/integer verification.
