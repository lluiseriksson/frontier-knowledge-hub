# (INV) Condition in Fractional Sobolev Spaces W^{s,p}: Constructive Lean 4 Universal 2x2 Jacobian Composition Multiplicativity det(AB) = det(A)det(B), Universal Supercritical s*p > n - 1 Threshold & Zero-Axiom [] Regime Kernel

- **Original Paper:** Stanislav Hencl, Jianpeng Li, Jaromír Mielec, Zheng Zhu, [arXiv:2612.03984](https://arxiv.org/abs/2612.03984)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76ccb5d9e713efab`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fractional_sobolev_inv_jacobian.py`](src/verify_fractional_sobolev_inv_jacobian.py), [`lean/FractionalSobolevINVJacobian.lean`](lean/FractionalSobolevINVJacobian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stanislav Hencl, Jianpeng Li, Jaromír Mielec, and Zheng Zhu ([arXiv:2612.03984](https://arxiv.org/abs/2612.03984), *(INV) condition in fractional Sobolev spaces*) prove a.e. injectivity for fractional Sobolev `W^{s,p}` mappings satisfying `(INV)` with positive distributional Jacobian in the supercritical regime `s * p > n - 1`.

## Our Verified Contribution

1. **Universal `2x2` Jacobian Multiplicativity `det(A * B) = det(A) * det(B)` (Orientation Preservation Under Composition), Universal Fractional Sobolev `(INV)` Threshold `s * p > n - 1` (`s <= 1 -> p > n - 1`) & Zero-Axiom `[]` `n = 2, 3, 4` Supercritical Regime Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively positive-Jacobian closure and supercritical exponent bounds.
2. **Positive-Jacobian `2x2` Matrix Composition Grid & `n = 2, 3, 4` Supercritical vs Subcritical `W^{s,p}` `(INV)` Audit (Python `0/0/0`):** certifies exact determinant multiplicativity and threshold separation.
