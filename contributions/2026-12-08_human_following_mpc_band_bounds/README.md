# Cycle #2187 — Human-Following MPC Tracking Corridor & Pinhole Depth (`arXiv:2612.11313`)

- **Paper:** Sukruthi Chidananda, *Memory-Augmented MPC for Human-Following robot in Cluttered Environments*, [`arXiv:2612.11313`](https://arxiv.org/abs/2612.11313) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_human_following_mpc_band_bounds.py`](./verify_human_following_mpc_band_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HumanFollowingMpcBandBounds.lean`](./lean/HumanFollowingMpcBandBounds.lean)

## Verified Core Results
1. **Safety-to-Tracking Corridor (`d_min = d_p + d_r`, `d_max = d_p + d_r + d_s`):** Exact ordering and width checks proving $d_{\min} \le d_{\max}$ and $d_{\max} - d_{\min} = d_s \ge 0$ for safety buffer radii $d_p, d_r, d_s \ge 0$.
2. **Pinhole Camera Coordinate Back-Projection & Kinematic Identity:** Exact rational checks on $X = (u - c_x) d / f_x$, $Y = (v - c_y) d / f_y$, $Z = d$ and discounted finite-horizon cost $\sum_{k=1}^H \gamma^k J(Q^{k+1}) \ge 0$.
