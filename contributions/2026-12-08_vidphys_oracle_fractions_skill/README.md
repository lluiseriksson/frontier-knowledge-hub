# Cycle #2180 — VidPhysOracle Fractions Skill Score & IoU Bounds (`arXiv:2612.11319`)

- **Paper:** Yihan Su, Yuhao Quan, Xiaoyu Xiao, Haoran Zhang, Xubo Yang, Tao Huang, Wei Li, *VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures*, [`arXiv:2612.11319`](https://arxiv.org/abs/2612.11319) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_vidphys_oracle_fractions_skill.py`](./verify_vidphys_oracle_fractions_skill.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/VidphysOracleFractionsSkill.lean`](./lean/VidphysOracleFractionsSkill.lean)

## Verified Core Results
1. **Fractions Skill Score Exact Bounds (`eq:fss`):** Exact rational checks confirming $\mathrm{FSS}_s(P, G) = 1 - \frac{\sum_x (f_P - f_G)^2}{\sum_x (f_P^2 + f_G^2)} \in [0, 1]$ for all nonnegative fraction fields $f_P, f_G \ge 0$ via pointwise $(f_P - f_G)^2 \le f_P^2 + f_G^2$, attaining $\mathrm{FSS}_s = 1$ iff $f_P = f_G$.
2. **Symmetric Jaccard IoU (`eq:iou`):** Exact verification that $J_t = |P_t \cap G_t| / |P_t \cup G_t| \in [0, 1]$ with $|P \cap G| \le |P \cup G|$ and exact swap symmetry.
