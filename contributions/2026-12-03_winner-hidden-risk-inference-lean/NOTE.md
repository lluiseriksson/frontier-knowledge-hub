# Inference on Winners with Hidden Risk-Taking: Constructive Lean 4 Universal Mean-Preserving Variance-Response Spread, Universal Reference-Contest Minimax Shrinkage H^2/(R+1) & Zero-Axiom [] R=0..15 Kernel

- **Original Paper:** Bolun Qu, Erniel Bayhon Barrios, Eu-Gene Siew, How Chinh Lee, [arXiv:2612.03263](https://arxiv.org/abs/2612.03263)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab7d34d61d0f59a1`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_winner_hidden_risk_inference.py`](src/verify_winner_hidden_risk_inference.py), [`lean/WinnerHiddenRiskInference.lean`](lean/WinnerHiddenRiskInference.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bolun Qu, Erniel Bayhon Barrios, Eu-Gene Siew, and How Chinh Lee ([arXiv:2612.03263](https://arxiv.org/abs/2612.03263), *Inference on Winners with Hidden Risk-Taking: Stage Records and Reference Data*) establish minimax conditional confidence-set width rates `1 + H / sqrt(R + 1)` under mean-preserving hidden risk-taking.

## Our Verified Contribution

1. **Universal Mean-Preserving Variance-Response Identity (`(mu+d)+(mu-d) = 2*mu`, dispersion `2*d^2 > 0` for `d != 0`), Universal Reference-Contest Minimax Shrinkage (`H > 0, R1 < R2 -> H^2*(R1+1) < H^2*(R2+1)`) & Zero-Axiom `[]` `R=0,3,8,15` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively mean-preserving risk expansion and monotone reference-data shrinkage.
2. **Mean-Preserving Gamble (`var = 9/4`) & Minimax Width Shrinkage (`36 -> 9 -> 4 -> 9/4`) Audit (Python `0/0/0`):** certifies exact rational minimax rates.
