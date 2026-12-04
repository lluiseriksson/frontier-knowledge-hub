# PONIX: Pseudo-Task-Free Continual Adaptation of Vision-Language-Action Models: Constructive Lean 4 Universal continual-buffer conservation proving replacing `d <= bOld` stale trajectories with `d` newly adapted trajectories leaves fixed buffer cardinality unchanged (`(bOld - d) + (bNew + d) = bOld + bNew`)

- **Original Paper:** Minseok Kim, Sangdon Park, [arXiv:2612.01467](https://arxiv.org/abs/2612.01467)
- **Date (UTC):** 2026-12-04T09:45:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e557c88364b21bab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ponix_continual_vla.py`](src/verify_ponix_continual_vla.py), [`lean/PonixContinualVla.lean`](lean/PonixContinualVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minseok Kim, Sangdon Park ([arXiv:2612.01467](https://arxiv.org/abs/2612.01467), *PONIX: Pseudo-Task-Free Continual Adaptation of Vision-Language-Action Models*) study PONIX: Pseudo-Task-Free Continual Adaptation of Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal continual-buffer conservation proving replacing `d <= bOld` stale trajectories with `d` newly adapted trajectories leaves fixed buffer cardinality unchanged (`(bOld - d) + (bNew + d) = bOld + bNew`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PONIX Continual-VLA Fixed-Buffer Experience-Replacement Conservation) (Python `0/0/0`, `e557c88364b21bab`):** exact-Q/integer verification.
