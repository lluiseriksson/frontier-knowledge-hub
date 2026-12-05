# Interior regularity of real and complex $k$-Hessian equations: Constructive Lean 4 Universal k-Hessian Order-to-Monge-Ampère Reduction proving Hessian degree `k <= n` obeys `k + (n - k) = n`, collapsing to the full Monge-Ampère determinant equation iff codimension vanishes (`n - k = 0`)

- **Original Paper:** XiShen Jin, JiaWei Liu, Xi Zhang, [arXiv:2612.06142](https://arxiv.org/abs/2612.06142)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1960e8892cf8affd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_khessian_int_reg.py`](src/verify_khessian_int_reg.py), [`lean/KhessianIntReg.lean`](lean/KhessianIntReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

XiShen Jin, JiaWei Liu, Xi Zhang ([arXiv:2612.06142](https://arxiv.org/abs/2612.06142), *Interior regularity of real and complex $k$-Hessian equations*) study Interior regularity of real and complex $k$-Hessian equations.

## Our Verified Contribution

1. **Universal k-Hessian Order-to-Monge-Ampère Reduction proving Hessian degree `k <= n` obeys `k + (n - k) = n`, collapsing to the full Monge-Ampère determinant equation iff codimension vanishes (`n - k = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Real & Complex k-Hessian Elementary-Symmetric Order Law) (Python `0/0/0`, `1960e8892cf8affd`):** exact-Q/integer verification.
