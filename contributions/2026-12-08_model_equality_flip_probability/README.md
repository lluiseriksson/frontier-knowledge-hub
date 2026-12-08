# Cycle #2128 — Black-Box Model Equality Flip Probability & Logit Shift Invariance (`arXiv:2612.11470`)

- **Paper:** Jiahao Zhang, Yicheng Peng, Yilong Wang, Suhang Wang, *One Character at a Time: Frustratingly Simple and Cost-Efficient Black-Box Model Equality Testing*, [`arXiv:2612.11470`](https://arxiv.org/abs/2612.11470) (`cs.LG`, `cs.CL`, `cs.CR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_model_equality_flip_probability.py`](./verify_model_equality_flip_probability.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ModelEqualityFlipProbability.lean`](./lean/ModelEqualityFlipProbability.lean)

## Verified Core Results
1. **Attention Output Shift Invariance (`50_discrete_attention_proof.tex`):** Exact check on softmax logit difference $b_m(i, k) = (A_m)_{ik} - (A_m)_{kk}$, confirming column-constant shift $(A_0)_{jk} + \lambda_k$ leaves every attention difference invariant!
2. **Paired Bernoulli Flip Probability Bounds (`lem:plain_different_pairs`):** Exact rational checks on $r = p_0(1 - p_1) + p_1(1 - p_0)$, proving $0 \le r \le 1$, symmetry $r(p_0, p_1) = r(p_1, p_0)$, null boundary $r(p, p) = 2p(1 - p)$, and dominance $r \ge |p_0 - p_1|^2$ cleanly in $\mathbb{Q}$.
