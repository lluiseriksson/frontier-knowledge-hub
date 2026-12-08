# Cycle #2043 — LoopMax Speculative Acceptance Probability & Rejection Recovery (`arXiv:2612.11533`)

- **Paper:** Haiquan Lu, Zigeng Chen, Xinchao Wang, *LoopMax: Aggressive Speculative Decoding for Looped Transformers*, [`arXiv:2612.11533`](https://arxiv.org/abs/2612.11533) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_loopmax_speculative_acceptance.py`](./verify_loopmax_speculative_acceptance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LoopmaxSpeculativeAcceptance.lean`](./lean/LoopmaxSpeculativeAcceptance.lean)

## Verified Core Results
1. **Unbiased Rejection-Sampling Exact Target Recovery (`eq:training-objective`, `5_method.tex`):** Exact rational checks on speculative token acceptance probability $\alpha(y) = \min\!\left(1, \frac{s(y)}{q(y)}\right)$ over finite token vocabularies: verifies total acceptance rate $A = \sum_y q(y)\alpha(y) = 1 - \mathrm{TV}(s, q)$ and residual distribution identity $q(y)\alpha(y) + (1-A)\frac{\max(s(y)-q(y),0)}{1-A} = s(y)$.
2. **Convex Distillation & Block-Mask Draft Length Scaling:** Exact checks of $\ell_{t,j}$ linear trade-off between cross-entropy and $L_1$ distribution alignment $|p - q|_1 = 2\,\mathrm{TV}(p,q)$.
