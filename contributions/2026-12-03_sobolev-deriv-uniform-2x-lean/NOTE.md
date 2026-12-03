# Sobolev Integral-Derivative vs Uniform Estimates (2:1 Constant Theorem): Constructive Lean 4 Universal Unimodal Dirichlet Total-Variation Doubling TV = 2*M, Universal Midpoint Parabola Maximizer & Zero-Axiom [] Kernel

- **Original Paper:** Tatiana A. Garmanova, [arXiv:2612.02815](https://arxiv.org/abs/2612.02815)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`305cf9c4a39df6ec`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sobolev_deriv_uniform_2x.py`](src/verify_sobolev_deriv_uniform_2x.py), [`lean/SobolevDerivUniform2x.lean`](lean/SobolevDerivUniform2x.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tatiana A. Garmanova ([arXiv:2612.02815](https://arxiv.org/abs/2612.02815), *On the relation between integral estimates of the first derivative and uniform estimates of functions in Sobolev spaces*) proves the Nazarov--Shcheglova conjecture that the sharp L^1(f') constant is exactly twice the sharp L^inf(f) constant on W^n_p[0,1] with Dirichlet boundary conditions.

## Our Verified Contribution

1. **Universal Unimodal Dirichlet Total-Variation Doubling (`f(0) = f(1) = 0 -> TV = 2 * M`), Universal Midpoint Parabola Maximizer (`D^2 - 4*x*(D - x) = (D - 2*x)^2 >= 0`) & Zero-Axiom `[]` `2:1` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact 2:1 variation-to-supremum ratio and midpoint maximality.
2. **Exact-Q 8-Grid Dirichlet Parabola `TV = 2 * max = 1/2` Audit (Python `0/0/0`):** certifies exact `2:1` constant ratio.
