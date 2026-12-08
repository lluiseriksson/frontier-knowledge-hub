# Research Pack: arXiv:2612.10950 (`ThirdOrderLangevinUniformBounds`)

- **Paper:** `arXiv:2612.10950` (`math.NA`)
- **Title:** Quantitative Convergence and Uniform Error Bounds for Third-Order Langevin Samplers
- **Authors:** Yahui Wang, Yingli Wang, Yinhao Wu
- **Sweep / Cycle:** `SW=19944` / `Cycle #1937` / `OPP-2026-12-08-19974`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural parameter region, discrete block error propagation (`th:transfer`), and curvature contraction conditions for third-order underdamped Langevin samplers: the critical friction-coupling domain $4 \le \frac{\gamma^2}{\xi} \le \xi$ (implying $\xi \ge 4$ and $|\gamma| \ge 4$), geometric contraction propagation $d_n \le C \rho^j \dots + \sum_{k=0}^{N-1} C \rho^{k n_{\mathrm{block}}} d_{n_{\mathrm{block}}}$, step-size admissibility regimes, and curvature interpolation matrix inequalities $J_0^\top S_h J_0 \preceq S_h$ and $J_1^\top S_h J_1 \preceq (1 - \delta) S_h$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_third_order_langevin_uniform_bounds.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/ThirdOrderLangevinUniformBounds.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
