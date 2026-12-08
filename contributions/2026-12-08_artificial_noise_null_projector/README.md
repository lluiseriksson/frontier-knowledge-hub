# Cycle #2161 — Bob Orthogonal Null Projector & Trace-Normalized AN Covariance (`arXiv:2612.11376`)

- **Paper:** Marcos Collares Bina, Prabhat Gupta, Rui Dinis, Marco Gomes, *Predictive-Covariance Artificial Noise for Near-Field Physical-Layer Security under Tracking Uncertainty*, [`arXiv:2612.11376`](https://arxiv.org/abs/2612.11376) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_artificial_noise_null_projector.py`](./verify_artificial_noise_null_projector.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ArtificialNoiseNullProjector.lean`](./lean/ArtificialNoiseNullProjector.lean)

## Verified Core Results
1. **Orthogonal Artificial-Noise Null Projector (`eq:bobprojector`):** Exact rational matrix verification of $P_\perp = I - \frac{h_b h_b^\top}{\|h_b\|^2}$ symmetry, idempotence $P_\perp^2 = P_\perp$, null-space orthogonality $P_\perp h_b = 0$, and rank trace $n - 1$.
2. **Trace-Normalized Predictive AN Covariance (`eq:bobcovariance`):** Exact checks on $Q = \frac{P_\perp \tilde Q P_\perp}{\operatorname{tr}(P_\perp \tilde Q P_\perp)}$ satisfying $\operatorname{tr}(Q) = 1$ and zero interference $h_b^\top Q h_b = 0$ at Bob's legitimate receiver.
