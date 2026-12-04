# GaussLM: Real-Time 2D Gaussian Image Fitting by Learned Levenberg-Marquardt Steps on Exact Per-Gaussian Curvature: Constructive Lean 4 Universal second-order fitting savings proving reaching target PSNR in `kl <= ks` learned LM curvature steps across `I` images saves exact `I * (ks - kl)` optimization passes vs first-order descent

- **Original Paper:** \v{S}imon Tibensk\'y, Marek Van\v{c}o, Gregor Rozinaj, Ivan Min\'arik, J\'an Fridrich, [arXiv:2612.03592](https://arxiv.org/abs/2612.03592)
- **Date (UTC):** 2026-12-04T04:50:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9cd7aaa59b8199d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gausslm_2d_lm_it.py`](src/verify_gausslm_2d_lm_it.py), [`lean/Gausslm2dLmIt.lean`](lean/Gausslm2dLmIt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

\v{S}imon Tibensk\'y, Marek Van\v{c}o, Gregor Rozinaj, Ivan Min\'arik, J\'an Fridrich ([arXiv:2612.03592](https://arxiv.org/abs/2612.03592), *GaussLM: Real-Time 2D Gaussian Image Fitting by Learned Levenberg-Marquardt Steps on Exact Per-Gaussian Curvature*) study GaussLM: Real-Time 2D Gaussian Image Fitting by Learned Levenberg-Marquardt Steps on Exact Per-Gaussian Curvature.

## Our Verified Contribution

1. **Universal second-order fitting savings proving reaching target PSNR in `kl <= ks` learned LM curvature steps across `I` images saves exact `I * (ks - kl)` optimization passes vs first-order descent (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GaussLM Learned Levenberg-Marquardt 2D-Gaussian Fitting Iteration Savings) (Python `0/0/0`, `d9cd7aaa59b8199d`):** exact-Q/integer verification.
