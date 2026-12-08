# Cycle #2030 — WorldGround3D Pinhole 3D Back-Projection & Masked Lifting Loss (`arXiv:2612.11709`)

- **Paper:** Shihao Wang, Zhiyuan Qi, Xinyu Wei, Yanjun Guo, Pengfei Wang, Xuyang Liu, Zhiding Yu, Lei Zhang, *WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild*, [`arXiv:2612.11709`](https://arxiv.org/abs/2612.11709) (`cs.CV`, `cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_worldground3d_monocular_lifting.py`](./verify_worldground3d_monocular_lifting.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/Worldground3dMonocularLifting.lean`](./lean/Worldground3dMonocularLifting.lean)

## Verified Core Results
1. **Exact Pinhole Camera Back-Projection (`eq:task_formulation`, `4_method.tex`):** Verifies forward–inverse algebraic identity $\mathbf{p}^{\mathrm{surf}}_{i,k} = z_{i,k} K^{-1}[u_{i,k}, v_{i,k}, 1]^\top$ for upper-triangular intrinsics $K$ with positive focal lengths $f_x, f_y > 0$, ensuring exact projective recovery $\frac{1}{z} K \mathbf{p}^{\mathrm{surf}} = [u, v, 1]^\top$.
2. **Masked Lifting Loss Convexity & GIoU Matching Margin (`eq:loss_lift`, `eq:loss_total`, `C_match`):** Exact rational checks on normalized foreground smooth-$L_1$ averages, linear convexity of total loss $\mathcal{L}$ in $\lambda_{\mathrm{cam}}, \lambda_{\mathrm{lift}} \ge 0$, and Hungarian matching penalty bounds $1 - \mathrm{GIoU} \in [0, 2]$.
