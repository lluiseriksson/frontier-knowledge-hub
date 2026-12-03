# Optimal Model-Free Learning in Average-Reward MDPs via Bellman Sharpness: Constructive Lean 4 Universal Poisson Shift Invariance, Universal Span Seminorm Invariance & Zero-Axiom [] Ergodic 2-State Poisson Kernel

- **Original Paper:** Matthew Zurek, Yudong Chen, [arXiv:2612.02786](https://arxiv.org/abs/2612.02786)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f7b52163458d1cf`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_avg_reward_mdp_span_bellman.py`](src/verify_avg_reward_mdp_span_bellman.py), [`lean/AvgRewardMdpSpanBellman.lean`](lean/AvgRewardMdpSpanBellman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Zurek and Yudong Chen ([arXiv:2612.02786](https://arxiv.org/abs/2612.02786), *Optimal Model-Free Learning in Average-Reward MDPs via Bellman Sharpness*) establish optimal model-free sample complexity in average-reward MDPs using Bellman sharpness and span seminorms.

## Our Verified Contribution

1. **Universal Average-Reward Poisson Equation Shift Invariance `(h + c*1) -> same gain g`, Universal Span Seminorm `||h||_span` Shift Invariance & Nonnegativity & Zero-Axiom `[]` Ergodic 2-State Poisson Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively gain invariance under bias shifts.
2. **Ergodic 2-State MDP Gain, Bias Potential & Span Seminorm Bellman Sharpness Audit (Python `0/0/0`):** certifies exact rational Poisson solutions.
