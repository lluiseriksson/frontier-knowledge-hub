# Frame Dependence of Transient Eigenvalue Excursions & Conley--Zehnder Index: Constructive Lean 4 Universal Orthogonal Frame-Change Trace Invariance, Universal Non-Normal Shear Frobenius Excursion Gap & Zero-Axiom [] (3,4,5) STM Kernel

- **Original Paper:** Fu-Yuen Hsiao, [arXiv:2612.03274](https://arxiv.org/abs/2612.03274)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`025bdddacc604437`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_conley_zehnder_frame_invariance.py`](src/verify_conley_zehnder_frame_invariance.py), [`lean/ConleyZehnderFrameInvariance.lean`](lean/ConleyZehnderFrameInvariance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fu-Yuen Hsiao ([arXiv:2612.03274](https://arxiv.org/abs/2612.03274), *Frame dependence of transient eigenvalue excursions of periodic orbits and the Conley-Zehnder index*) shows that intra-period STM eigenvalues are frame-dependent whereas singular values/Frobenius norms and the Conley--Zehnder index are frame-invariant.

## Our Verified Contribution

1. **Universal Orthogonal Frame-Change Trace Invariance `Tr(O*M*O^T) = (p^2+q^2)*Tr(M)`, Universal Non-Normal Shear Transient-Excursion Gap (`Tr=2, det=1` unit eigenvalues yet `||M||_F^2 = 2 + k^2 > 2` for `k != 0`) & Zero-Axiom `[]` `(3,4,5)` STM Frobenius-Invariance Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively orthogonal frame invariance and non-normal transient amplification.
2. **Non-Normal Shear `M = [[1,3],[0,1]]` Under `(3/5, 4/5)` Orthogonal Frame Rotation (`Tr=2, det=1, ||M||_F^2=11`) Audit (Python `0/0/0`):** certifies exact rational STM invariants.
