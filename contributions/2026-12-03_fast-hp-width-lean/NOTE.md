# On fast hyperparameter transfer across width and training horizon: Constructive Lean 4 Universal width-horizon transfer bound proving tuning on narrower width (`ws < wl`) and shorter/equal horizon (`1 <= ts <= tl`) strictly lowers tuning cost (`ws * ts < wl * tl`)

- **Original Paper:** Garrett G. Wen, Alberto Bietti, Nikhil Ghosh, Theodor Misiakiewicz, Denny Wu, [arXiv:2612.01449](https://arxiv.org/abs/2612.01449)
- **Date (UTC):** 2026-12-04T07:17:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a08ec6b6603dc303`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fast_hp_width.py`](src/verify_fast_hp_width.py), [`lean/FastHpWidth.lean`](lean/FastHpWidth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Garrett G. Wen, Alberto Bietti, Nikhil Ghosh, Theodor Misiakiewicz, Denny Wu ([arXiv:2612.01449](https://arxiv.org/abs/2612.01449), *On fast hyperparameter transfer across width and training horizon*) study On fast hyperparameter transfer across width and training horizon.

## Our Verified Contribution

1. **Universal width-horizon transfer bound proving tuning on narrower width (`ws < wl`) and shorter/equal horizon (`1 <= ts <= tl`) strictly lowers tuning cost (`ws * ts < wl * tl`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Width-and-Horizon Hyperparameter-Transfer Bilinear Proxy Compute Dominance) (Python `0/0/0`, `a08ec6b6603dc303`):** exact-Q/integer verification.
