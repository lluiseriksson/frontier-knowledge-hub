# Coarse graining without observables: the three-dimensional Ising model in the derivative expansion: Constructive Lean 4 Universal Wilsonian Coarse-Graining Split proving UV bare potential parameter `vTot` decomposed into Wilson-Fisher IR fixed-point exponent `vIr` and irrelevant higher-derivative flow `1 <= vUv` (`vIr + vUv = vTot`) satisfies `vIr < vTot` and `vTot - vIr = vUv`.

- **Original Paper:** Alfio Bonanno, [arXiv:2611.35693](https://arxiv.org/abs/2611.35693)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f3320ad49c874b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ising3d_deriv_cg.py`](src/verify_ising3d_deriv_cg.py), [`lean/Ising3dDerivCg.lean`](lean/Ising3dDerivCg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alfio Bonanno ([arXiv:2611.35693](https://arxiv.org/abs/2611.35693), *Coarse graining without observables: the three-dimensional Ising model in the derivative expansion*) study Coarse graining without observables: the three-dimensional Ising model in the derivative expansion.

## Our Verified Contribution

1. **Universal Wilsonian Coarse-Graining Split proving UV bare potential parameter `vTot` decomposed into Wilson-Fisher IR fixed-point exponent `vIr` and irrelevant higher-derivative flow `1 <= vUv` (`vIr + vUv = vTot`) satisfies `vIr < vTot` and `vTot - vIr = vUv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Ising Derivative-Expansion Wilsonian IR-Fixed-Point vs UV-Step Gap) (Python `0/0/0`, `7f3320ad49c874b1`):** exact-Q/integer verification.
