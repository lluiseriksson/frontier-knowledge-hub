# Cycle #1987 — Kalman Drift Gain Optimality & Flow-Matching Interpolation (`arXiv:2612.11383`)

- **Paper:** Jiahao Tian, Qingsong Xie, Zhifeng Li, Chi Zhang, *AVCache: Cross-Modal-Aware Diffusion Caching for Fast Audio-Video Generation*, [`arXiv:2612.11383`](https://arxiv.org/abs/2612.11383) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_avcache_kalman_flow_drift.py`](./verify_avcache_kalman_flow_drift.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/AvcacheKalmanFlowDrift.lean`](./lean/AvcacheKalmanFlowDrift.lean)

## Verified Core Results
1. **Optimal MMSE Scalar Kalman Gain & Posterior Variance Collapse (`eq:supp-kf`):** Given prior variance $P_{t|t-1} = P_{t-1|t-1} + Q > 0$ and observation noise $R > 0$, $K^* = P/(P+R) \in (0,1)$ annihilates $\partial P_{t|t}(K)/\partial K = -2(1-K)P + 2KR = 0$, strictly minimizing posterior variance $P_{t|t}(K^*) = (1-K^*)P = PR/(P+R) < \min(P, R)$, while state update $(1-K)\hat{r} + K z = \hat{r} + K(z - \hat{r})$.
2. **Joint Flow-Matching Schedule & Asynchronous Coupling Bound:** Affine path $x_t^m = (1-t)x_0^m + t x_1^m$ satisfies exact velocity conservation $\frac{d}{dt}x_t^m = x_1^m - x_0^m$, endpoint interpolation, and per-modality residual caching identity $O_t^m - (I_t^m + \hat{R}^m) = R_t^m - \hat{R}^m$.
