# Mutual Information & Global Index for Conformal Nets: Constructive Lean 4 Vacuum Complement Duality, SSA Monotonicity & Global-Index Multiplicativity

- **Original Paper:** Feng Xu, [arXiv:2612.01718](https://arxiv.org/abs/2612.01718)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fd7a60f2461a7f57`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_conformal_net_mutual_info.py`](src/verify_conformal_net_mutual_info.py), [`lean/ConformalNetMutualInfo.lean`](lean/ConformalNetMutualInfo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Feng Xu ([arXiv:2612.01718](https://arxiv.org/abs/2612.01718), *Mutual information and the global index for conformal nets*) establishes finiteness bounds for two-interval vacuum mutual information and proves a complementary-interval identity linking mutual information to the central charge and global index `μ`.

## Our Verified Contribution

1. **Vacuum Complement Duality, SSA Monotonicity, Global-Index Multiplicativity & Holomorphic Rigidity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) for any pure vacuum 4-interval circle partition (`S(A∪B) = S(C∪D)`), `I(A,B) - I(C,D) = (S(A)+S(B)) - (S(C)+S(D))`, and strong subadditivity implies `I(A,B) <= I(A, B∪C)`; (b) exact tensor-product multiplicativity of the global index `μ(A ⊗ B) = μ(A) * μ(B)` (`∑_{i,j} (d_i e_j)^2 = (∑ d_i^2)(∑ e_j^2)`); and (c) holomorphic rigidity: `μ(1 :: ds) >= 1` with `μ = 1 <-> globalIndex ds = 0`.
2. **2,122-Check Conformal-Net Global-Index & SSA Audit (Python `0/0/0`):** Audits 36 rational conformal-net tensor-product global indices, 625 vacuum complement-duality partitions, and 1,461 SSA monotonicity checks.
