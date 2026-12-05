# Cycle #473 — arXiv:2611.32347 (`Beyond Hard Tokens: Predictive Memory for Multimodal Protein Generation`)

**Authors:** Xiaoliang Shi, Zichen Wang, Zhijian Wei, Zhanpeng Shi, Zhenghong Zhou, Yunpeng Wang, Shuangjia Zheng
**Source:** [arXiv:2611.32347](https://arxiv.org/abs/2611.32347) (`main.tex`, `2_method.tex`, `3_results.tex`, `analysis_controls.tex`)

## Key Findings & Independent Verification

1. **Convex-Hull Boundedness, Affine Read Recovery & Branch-Local CFG Isolation (`sec:2_method`, `eq:pm_topk–pm_pairs`):**
   - Verified in pure rational (`Fraction`, zero floats) arithmetic across 4-D toy token embeddings and top-$k$ rational probability distributions that $\mu_{t,i}^{b,m} = \sum_{v \in K_{t,i}^{b,m}} \widetilde p(v) E_m(v)$ satisfies exact componentwise convex-hull enclosure ($\min_v E_m(v) \le \mu \le \max_v E_m(v)$), baseline recovery at $\lambda = 0$ and $t = 0$, motif/BOS exclusion invariants $\mathcal{A}_t^{b,m} \cap \mathcal{P} = \varnothing$, and zero cross-branch conditioning leakage across $\mathcal{B} = \{(+,S), (+,X), (u_S,S), (u_X,X)\}$.
   - Verified track-wise CFG weight identity $g = \ell^{u_m} + w_m(\ell^+ - \ell^{u_m}) = \ell^+$ at $w_m = 1$, step-independent single-overwrite cache complexity $O(L \sum_{(b,m)\in\mathcal{B}} d_m)$, and full joint scoring over DPLM-2.1's $2^{13} = 8,192$ factorized binary structure codes.
2. **Exact Audit of Unconditional Co-Generation, Motif Scaffolding & Counterfactual Controls (`tab:main`, `tab:motif`, `tab:counterfactual_controls_full`):**
   - Cross-checked every Table 1 (`30` deltas) and Table 2 (`30` deltas) improvement in exact fixed-point rational arithmetic: unguided PredMem boosts Success% by `+48.72 pp` on ESM3 (`33.36 -> 82.08`, cutting `scRMSD` by `-29.59` Å from `31.91 -> 2.32` Å), `+17.72 pp` on DPLM-2.1 (`28.88 -> 46.60`), and `+3.60 pp` on DPLM-2 (`29.80 -> 33.40`); on motif scaffolding (`2,400` outputs across `24` variants), PredMem expands `#Clusters` in all `6/6` comparisons (`+11.4` on ESM3+CFG, `+7.4` on ESM3 unguided).
   - Verified all `12` counterfactual deltas (`tab:counterfactual_controls_full`): on ESM3, entropy-floor control retains `39.1 / 48.7 = 80.29%` of the gain (`33.4 -> 72.5%` vs `82.1%`), position-shift retains only `15.4 / 48.7 = 31.62%` (`48.8%`), and doubling compute ($2T$) yields `+1.1 pp` (`34.5%`).
3. **Complete Temperature-Grid Accounting & Memory Audit (`app:analysis_controls`):**
   - Verified the `144`-configuration sweep identity: `3 models * 2 tasks * 2 methods * 12 temperatures = 144` runs totaling `72 * 200 + 72 * 192 = 14,400 + 13,824 = 28,224` generated proteins, and confirmed `ESM3` CFG+PredMem peak `0.0137` GiB aligns with `<= 0.014` GiB while noting Table `tab:overhead` reports batch-1 DPLM-2.1 peak `0.0489` GiB (`0.12` GiB only at batch size 10).
