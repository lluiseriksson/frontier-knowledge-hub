# A Derivative-Free Proximal Gradient Method with Adaptive Finite-Difference Control: Constructive Lean 4 Universal Finite-Difference Precision Margin proving refined perturbation step `hStep < hMax` strictly reduces gradient-approximation radius by `1 <= hMax - hStep` with exact sum `hStep + (hMax - hStep) = hMax`

- **Original Paper:** Matteo Lapucci, Marco Sciandrone, Elisa Trasatti, [arXiv:2612.05823](https://arxiv.org/abs/2612.05823)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0120c861fcfa952d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_df_prox_grad_fd.py`](src/verify_df_prox_grad_fd.py), [`lean/DfProxGradFd.lean`](lean/DfProxGradFd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matteo Lapucci, Marco Sciandrone, Elisa Trasatti ([arXiv:2612.05823](https://arxiv.org/abs/2612.05823), *A Derivative-Free Proximal Gradient Method with Adaptive Finite-Difference Control*) study A Derivative-Free Proximal Gradient Method with Adaptive Finite-Difference Control.

## Our Verified Contribution

1. **Universal Finite-Difference Precision Margin proving refined perturbation step `hStep < hMax` strictly reduces gradient-approximation radius by `1 <= hMax - hStep` with exact sum `hStep + (hMax - hStep) = hMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Finite-Difference Proximal-Gradient Step-Control Margin) (Python `0/0/0`, `0120c861fcfa952d`):** exact-Q/integer verification.
