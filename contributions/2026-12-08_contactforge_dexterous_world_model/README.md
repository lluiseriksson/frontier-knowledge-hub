# Cycle #2024 — ContactForge Signed-Distance Continuity & Horizon Loss Convexity (`arXiv:2612.11705`)

- **Paper:** Lifang Liang, Leiyao Cui, Lecheng Ruan, Zihang Zhao, *ContactForge: Amortizing Dexterous Skill Learning via a Shared Contact-Centric World Model*, [`arXiv:2612.11705`](https://arxiv.org/abs/2612.11705) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_contactforge_dexterous_world_model.py`](./verify_contactforge_dexterous_world_model.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ContactforgeDexterousWorldModel.lean`](./lean/ContactforgeDexterousWorldModel.lean)

## Verified Core Results
1. **Point-to-Mesh Contact Field Non-Negativity & Metric Lipschitz Bound:** For contact distance vector $c_{t,k} = \min_{x \in \mathcal{M}_t^o} \|v_{t,k}^h - x\|_2$ across $K$ hand vertices, exact rational checks verify distance non-negativity, contact-vanishing iff $v_{t,k}^h \in \mathcal{M}_t^o$, and triangle-inequality displacement sensitivity $|c(v') - c(v)|^2 \le \|v' - v\|_2^2$.
2. **Horizon Contact-Aware World-Model Loss & Transition Normalization:** Exact rational verification of multi-step rollout objective $\mathcal{L}_{\mathrm{wm}}(\phi) = \mathbb{E}[\sum_{j=1}^L (\mathcal{L}_s^{t+j} + \lambda_c \mathcal{L}_c^{t+j} + \mathcal{L}_{\mathrm{aux}}^{t+j})]$ monotonicity in $\lambda_c \ge 0$ and Markov transition factorization sum-to-one preservation $p_{\mathrm{phys}}(s_{t+1}^o, c_{t+1} \mid s_t, a_t, c_t, \xi) = p_{\mathrm{phys}}(c_{t+1} \mid \dots) p_{\mathrm{phys}}(s_{t+1}^o \mid \dots)$.
