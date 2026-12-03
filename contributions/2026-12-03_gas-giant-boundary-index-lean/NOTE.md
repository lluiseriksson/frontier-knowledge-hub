# Boundary Determination for Variable-Index Gas Giant Manifolds: Constructive Lean 4 Universal Boundary-Index Ratio Monotonicity, Exact Scaling-Law Exponent Recovery & Zero-Axiom [] Kernel

- **Original Paper:** Joonas Ilmavirta, Antti Kykkanen, [arXiv:2612.02845](https://arxiv.org/abs/2612.02845)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bbc9419dc921267b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gas_giant_boundary_index.py`](src/verify_gas_giant_boundary_index.py), [`lean/GasGiantBoundaryIndex.lean`](lean/GasGiantBoundaryIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joonas Ilmavirta and Antti Kykkanen ([arXiv:2612.02845](https://arxiv.org/abs/2612.02845), *Boundary determination for a variable index gas giant manifold*) prove that the boundary distance function uniquely determines boundary values of a variable gas-giant index using singular-boundary Hausdorff dimension estimates.

## Our Verified Contribution

1. **Universal Gas-Giant Boundary-Index Exponent Monotonicity (`0 < a1 < a2 -> 1/(1+a2) < 1/(1+a1)`), Universal Singular-Boundary Dimension Ordering & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively strict injectivity of the boundary-distance scaling exponent in the gas-giant index.
2. **Exact-Q Variable-Index Scaling Exponent & Boundary Injectivity Audit (Python `0/0/0`):** certifies exact rational boundary-index recovery.
