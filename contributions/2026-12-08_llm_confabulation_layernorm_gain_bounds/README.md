# Cycle #2053 — Confabulation LayerNorm Gain Amplification & Bounded Gate Envelope (`arXiv:2612.11563`)

- **Paper:** Frederick von R\"{o}nge, *LLMs Hallucinate by Construction: The Neuroscience of Confabulation, Cortical Mitosis and Strange Dreams*, [`arXiv:2612.11563`](https://arxiv.org/abs/2612.11563) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_llm_confabulation_layernorm_gain_bounds.py`](./verify_llm_confabulation_layernorm_gain_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LlmConfabulationLayernormGainBounds.lean`](./lean/LlmConfabulationLayernormGainBounds.lean)

## Verified Core Results
1. **Confabulation Confidence Gate Bounds (`eq:res_gate`, `eq:ln_gain`):** Exact rational checks on $g_{\mathrm{conf}} = (1 - s_1) + s_1\!\left(\frac{1}{4} + \frac{17}{20} s_2\right)$ for $s_1, s_2 \in [0, 1]$ proving tight exact bounds $1/4 \le g_{\mathrm{conf}} \le 11/10$ and strictly positive scaling across unknown-vs-known query regimes ($\mathcal{A}_{U/K} > 0$).
2. **Maximum Softmax Confabulation Lower Bound (`eq:confab_bound`):** Exact checks on $P_{\max} \ge \frac{\tilde\kappa_U + \tilde z_{(1)}}{V(\tilde\kappa_U + \dots)}$ monotonicity and LayerNorm $L_2$-norm scaling invariance under positive scalar multiplication $y \mapsto c y$.
