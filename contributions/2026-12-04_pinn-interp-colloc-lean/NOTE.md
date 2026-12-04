# A Learnable Interpolant Flow Sampling Method for Physics-Informed Neural Networks: Constructive Lean 4 Universal collocation-budget conservation proving shifting `d <= nBnd` adaptive collocation points from boundary to high-residual PDE interior preserves total sample budget (`(nInt + d) + (nBnd - d) = nInt + nBnd`)

- **Original Paper:** Congying Chang, Shilun Wei, Kejun Tang, Zhengan Yao, Zhihong Xia, [arXiv:2612.00900](https://arxiv.org/abs/2612.00900)
- **Date (UTC):** 2026-12-04T12:05:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35df4259244ab4b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinn_interp_colloc.py`](src/verify_pinn_interp_colloc.py), [`lean/PinnInterpColloc.lean`](lean/PinnInterpColloc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Congying Chang, Shilun Wei, Kejun Tang, Zhengan Yao, Zhihong Xia ([arXiv:2612.00900](https://arxiv.org/abs/2612.00900), *A Learnable Interpolant Flow Sampling Method for Physics-Informed Neural Networks*) study A Learnable Interpolant Flow Sampling Method for Physics-Informed Neural Networks.

## Our Verified Contribution

1. **Universal collocation-budget conservation proving shifting `d <= nBnd` adaptive collocation points from boundary to high-residual PDE interior preserves total sample budget (`(nInt + d) + (nBnd - d) = nInt + nBnd`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PINN Interpolant-Flow Interior-vs-Boundary Collocation Conservation) (Python `0/0/0`, `35df4259244ab4b2`):** exact-Q/integer verification.
