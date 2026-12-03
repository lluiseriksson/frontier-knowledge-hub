# Mixed-Precision Stationary Iterations: Constructive Lean 4 Universal Geometric Linear-Rate Contraction Induction D^k * e_k <= rho^k * e_0, Strict Step Contraction & Zero-Axiom [] 5-Step Kernel

- **Original Paper:** Ichitaro Yamazaki, Daniel B. Szyld, [arXiv:2612.03055](https://arxiv.org/abs/2612.03055)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`778b19371d3da165`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mixed_prec_stationary_ir.py`](src/verify_mixed_prec_stationary_ir.py), [`lean/MixedPrecStationaryIr.lean`](lean/MixedPrecStationaryIr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ichitaro Yamazaki and Daniel B. Szyld ([arXiv:2612.03055](https://arxiv.org/abs/2612.03055), *Mixed-precision Stationary Iterations*) prove that mixed-precision iterative refinement preserves the linear convergence rate of uniform double-precision stationary iterations while reducing data movement.

## Our Verified Contribution

1. **Universal Geometric Linear-Rate Contraction Induction (`(∀ k, D*e(k+1) <= rho*e(k)) -> ∀ k, D^k*e(k) <= rho^k*e(0)`), Universal Single-Step Strict Contraction & Zero-Axiom `[]` `rho = 2/5` 5-Step Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact linear-rate geometric decay for arbitrary iteration depth `k`.
2. **5-Step Exact-Q Geometric Residual Decay (`5/2 -> 16/625`) Audit (Python `0/0/0`):** certifies exact rational convergence.
