# Cycle #2046 — Flow-Matching Interpolation & Relative-Difficulty Scaling (`arXiv:2612.11542`)

- **Paper:** Aryan Das, Surjo Dey, Koushik Biswas, Shubham Kumar Nigam, Arnab Bhattacharya, Vinay Kumar Verma, *Learning from Relative Difficulty: Reducing the Sample-Noise Confound in Diffusion Models*, [`arXiv:2612.11542`](https://arxiv.org/abs/2612.11542) (`cs.CV`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_diffusion_relative_difficulty_confound.py`](./verify_diffusion_relative_difficulty_confound.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DiffusionRelativeDifficultyConfound.lean`](./lean/DiffusionRelativeDifficultyConfound.lean)

## Verified Core Results
1. **Linear Rectified-Flow Velocity Field (`eq:rpbt_noisy_input`):** Exact rational checks on $\mathbf{x}_t = (1-t)\mathbf{x}_0 + t\boldsymbol{\epsilon}$ confirming boundary endpoints $\mathbf{x}_0 = \mathbf{x}_0$, $\mathbf{x}_1 = \boldsymbol{\epsilon}$, and constant instantaneous velocity $\frac{\mathbf{x}_{t_2} - \mathbf{x}_{t_1}}{t_2 - t_1} = \boldsymbol{\epsilon} - \mathbf{x}_0 = \mathbf{u}_t$.
2. **Clamped Pairwise Difficulty Normalization (`eq:rpbt_pair_loss`):** Exact verification that $s_k = \max(\tfrac{\ell_a + \ell_b}{2}, \delta) \ge \delta > 0$ prevents division-by-zero blowup, while relative difficulty $\Delta_k = \frac{\ell_k^+ - \ell_k^-}{\tau s_k}$ reverses sign cleanly under ordering inversion and preserves scale invariance when $\ell_a, \ell_b \ge \delta$.
