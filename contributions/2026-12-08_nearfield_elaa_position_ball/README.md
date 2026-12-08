# Cycle #2156 — Near-Field ELAA Array Partition & Uncertainty Ball (`arXiv:2612.11473`)

- **Paper:** Marcos Collares Bina, Joao Martins, Joao Guerreiro, Rui Dinis, Marco Gomes, *Sensing-Assisted Adaptive Null Steering for Near-Field Physical Layer Security with Distributed ELAAs*, [`arXiv:2612.11473`](https://arxiv.org/abs/2612.11473) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_nearfield_elaa_position_ball.py`](./verify_nearfield_elaa_position_ball.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/NearfieldElaaPositionBall.lean`](./lean/NearfieldElaaPositionBall.lean)

## Verified Core Results
1. **Distributed ELAA Partition (`eq:architectures`):** Exact antenna count conservation across $1 \times N_{\text{tot}}$, $2 \times (N_{\text{tot}}/2)$, and $4 \times (N_{\text{tot}}/4)$ modular sub-array configurations.
2. **2D Eavesdropper Position Uncertainty Ball (`eq:position_uncertainty`, `eq:distance`):** Exact rational checks on $\Delta x_k^2 + \Delta y_k^2 \le \rho^2$ norm positivity and squared distance triangle bounds.
