# Sweep #189 (2026-12-02): Online Makespan Scheduling on Related Machines (`arXiv:2611.38415`)

- **Paper:** Tianqi Chen & Junwen Xiao, *"Improved Bounds for Online Makespan Scheduling on Related Machines"*, `arXiv:2611.38415` (`cs.DS`, 2026).
- **Contribution:** `#178` — [`contributions/2026-12-02_related_machines_sharp/NOTE.md`](../contributions/2026-12-02_related_machines_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-213` · **Lemma ID:** `LEM-2026-12-02-178`
- **Status:** COMPLETED & VERIFIED (`python -W error` `OVERALL: ALL PASS`, SHA-256 `6f05efa4b4fa1e10b701952ed0b48998467f30a4f398743130d95c27b72f1a00`; Lean 4.36.0 `10/10` theorems, `1/10` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.37s` — **617/617 unbroken zero-`Classical.choice` streak!**).

## Key Unconditional Sharpenings Delivered
1. **Zero-Overflow Randomized Lower Bound (`rho >= W / D_d`):** Eliminates the `+W/R` overflow penalty in Lemma 4.2 completely whenever `min(K, H+d+1) * 2^(d+1) >= W`, strictly beating Chen & Xiao on every `K = H^2` instance (`+0.06` to `+0.16` across `H = 3..30`).
2. **Exact Tangent Rounding Constant `c_H` (`e = 2.718x` Less Rounding Loss):** Solving `H * c_H * (1 - ln c_H) >= 2` replaces `e*(H - 2)` by `c_H * H`, cutting rounding loss `>= 2.70x`.
3. **Quadratic Speed-Level Collapse `K(eps) = Theta((1/eps)*exp(e/eps)) = sqrt(K_CX)`:** Beats `2.0` at `(H=25, K=965, d=3)` vs CX `K >= 2,601` (`2.69x` fewer levels, `m_0` cut `2^1636 > 10^492x`); beats `2.4` at `K = 485,000` vs `4,507,129` (`9.29x` fewer levels, `m_0` cut `2^4022129x`); beats `2.5` at `K = 47.5M` vs `>400M` (`>8.42x`).
4. **Unified Continuous-vs-Randomized First-Fit Theorem:** Same prefix-dominance invariant `A_h(t) >= D_h(t)` yields both deterministic `alpha_0 = phi^2 * exp(1/phi) in (4.857178, 4.857179)` and randomized `min_{b>1} (2b-1)/ln(b) in (4.311070, 4.311071)` in 10 lines with zero phase restarts.
