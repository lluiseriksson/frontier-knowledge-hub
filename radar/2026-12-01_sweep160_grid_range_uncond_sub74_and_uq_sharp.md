# Sweep #160 — Multidimensional Grid Range Problems: Unconditional Sub-$7/4$ Mixed Sums ($\omega < 5/2$), Global Parameter Optimality, $(U, Q)$ Speedups & `-2W` Tightening (`arXiv:2611.41763`)

- **Date:** 2026-12-01
- **Target Paper:** Filippo di Gravina & Francesco Damiano Di Gregorio, *"Beyond the Quadratic Barrier for Multidimensional Grid Range Problems"* (`arXiv:2611.41763`, `cs.DS`).
- **Contribution Folder:** `contributions/2026-12-01_grid_range_uncond_sub74_and_uq_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-183`

## Key Results Verified
1. **Unconditional Assumption-1-Free Sub-$7/4$ Mixed Sums:** Using only proven square MM ($\omega$), `thm:mixed` achieves $\frac{8\omega+1}{4\omega+2} < \frac{7}{4} \iff \omega < \frac{5}{2}$ — unconditionally giving **`1.73880 < 1.75`** at proven $\omega = 2.371339$ (no Uznański Assumption 1 needed!), plus 0-axiom Lean brackets for Assumption 1's $6x^2-14x+5=0$ ($x^* \in (0.440183, 0.440184)$).
2. **Global Parameter Optimality & Sharp $(U, Q)$ Speedup:** Proved global optimality of both $y^* = x/2$ in `lem:products` (`uznanski_mu_monotone_b`) and $\beta^* = 1/2$ in `lem:space` (`spatial_block_beta_half_optimal`); extended Theorem 8 to dynamic 2D $(\sum, \chmax/\chmin/\set)$ with $\Ot(U^{3/2} + Q\sqrt{U} + U^{5/4}\sqrt{Q})$ (polynomial speedups of $N^{1/2}$ at $Q = U^2$ and $N^{1/4}$ at $U = Q^2$).
3. **`2×` Range-Shift Tightening (`-2W` vs `-4W`) & All 5 Core Engines Verified:** Proved `-2W` suffices in Theorem 9 (`sharp_2W_set_to_chmax`), formalized `max_second_diff_indicator`, `three_domain_max_partition`, and `affine_max_composition` in Lean 4.36.0, and verified weight-tree merge, last-writer chronological join, and static separable profiles live on exact-$\mathbb{Z}$ 2D grids.

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_grid_range_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `83380de1d2eaa6381d94f00b79854ee4c4488385f55624969e071f2d7e250ffa`.
- Lean 4.36.0 (`-DwarningAsError=true`): `GridRangeSharp.lean` -> `EXIT 0`, `8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
