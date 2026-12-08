# Cycle #2166 — GRPO Coordination-State Aliasing & TV Distance (`arXiv:2612.11363`)

- **Paper:** Han Song et al., *Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning*, [`arXiv:2612.11363`](https://arxiv.org/abs/2612.11363) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_grpo_aliasing_total_variation.py`](./verify_grpo_aliasing_total_variation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GrpoAliasingTotalVariation.lean`](./lean/GrpoAliasingTotalVariation.lean)

## Verified Core Results
1. **Structural-Retrieval State Aliasing (`eq:structural-retrieval`, `prop:coord-state-aliasing`):** Exact rational simplex checks showing $P(O_t \mid c) = (1 - \rho) Q + \rho P_c^{\text{ret}}$ yields $\mathrm{TV}(P(O_t \mid A), P(O_t \mid B)) = \rho\, \mathrm{TV}(P_A^{\text{ret}}, P_B^{\text{ret}}) \le \rho$.
2. **Symmetric Gradient Cancellation (`prop:grpo-gradient-cancellation`):** Exact checks on $J_{\text{local}} = \frac{1}{2}q + \frac{1}{2}(1-q) = \frac{1}{2}$ aliasing invariance under equal context priors.
