# Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation: Constructive Lean 4 Universal Training-Shift Recovery Identity proving that subtracting an exact training-induced logit bias `b` from shifted scores `(z1 + b)` and `(z2 + b)` exactly recovers original scores `(z1 + b) - b = z1` and preserves all pairwise score margins `(z1 + b) - (z2 + b) = z1 - z2`

- **Original Paper:** Ruijie Wang, Bowen Fan, Tarcisio Mendes de Farias, Ana-Claudia Sima, Michael Krauthammer, [arXiv:2612.04920](https://arxiv.org/abs/2612.04920)
- **Date (UTC):** 2026-12-04T18:59:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`383a33a5271c998e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recenter_selfdist.py`](src/verify_recenter_selfdist.py), [`lean/RecenterSelfdist.lean`](lean/RecenterSelfdist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruijie Wang, Bowen Fan, Tarcisio Mendes de Farias, Ana-Claudia Sima, Michael Krauthammer ([arXiv:2612.04920](https://arxiv.org/abs/2612.04920), *Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation*) study Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation.

## Our Verified Contribution

1. **Universal Training-Shift Recovery Identity proving that subtracting an exact training-induced logit bias `b` from shifted scores `(z1 + b)` and `(z2 + b)` exactly recovers original scores `(z1 + b) - b = z1` and preserves all pairwise score margins `(z1 + b) - (z2 + b) = z1 - z2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Privileged On-Policy Self-Distillation Inference-Time Shift Recentering Identity) (Python `0/0/0`, `383a33a5271c998e`):** exact-Q/integer verification.
