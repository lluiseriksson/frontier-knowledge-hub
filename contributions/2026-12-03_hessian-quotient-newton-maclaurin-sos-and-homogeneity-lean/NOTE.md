# Hessian Quotient Equations sigma_n/sigma_k = 1: Constructive Lean 4 3D Newton-Maclaurin Sum-of-Squares Rigidity & Elementary-Symmetric Scaling Homogeneity

- **Original Paper:** Ning Cao & Feida Jiang, [arXiv:2612.02297](https://arxiv.org/abs/2612.02297)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f838ef8677827c2a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hessian_quotient_newton.py`](src/verify_hessian_quotient_newton.py), [`lean/HessianQuotientNewton.lean`](lean/HessianQuotientNewton.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ning Cao and Feida Jiang ([arXiv:2612.02297](https://arxiv.org/abs/2612.02297), *Liouville theorem for the Hessian quotient equations `σ_n / σ_k = 1`*) prove a Liouville rigidity theorem for strictly convex entire `C^2` solutions to `σ_n(D^2 u) / σ_k(D^2 u) = 1` in `R^n` (`1 <= k < n`), building on the Newton–Maclaurin inequalities and scaling homogeneity of elementary symmetric polynomials `σ_k`.

## Our Verified Contribution

1. **3D Newton–Maclaurin Sum-of-Squares Rigidity & All-`n` Scaling Homogeneity (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) exact SOS identities `2(σ_1^2 - 3 σ_2) = (x-y)^2 + (y-z)^2 + (z-x)^2 >= 0` with rigidity `σ_1^2 = 3 σ_2 <-> x = y = z`, AND `2(σ_2^2 - 3 σ_1 σ_3) = (xy-yz)^2 + (yz-zx)^2 + (zx-xy)^2 >= 0`; AND (b) universal elementary-symmetric homogeneity `elemSym k (map (c * ·) xs) = c^k * elemSym k xs` for EVERY list `xs : List Int`, EVERY `k : Nat`, and EVERY `c : Int`!
2. **956-Check `n = 3, 4` Newton–Maclaurin & Isotropic Quotient Audit (Python `0/0/0`):** Audits `125` 3D Newton/Maclaurin triples, `768` 4D Newton inequalities in exact `Fraction`, and `63` isotropic `σ_n/σ_k` checks.
