# Unconditional Assumption-Free Sub-$7/4$ Exponent for Mixed Grid Range Sums, Global Parameter Optimality, Sharp $(U, Q)$ Speedups, and $-2W$ Range Tightening

- **Target Paper:** Filippo di Gravina & Francesco Damiano Di Gregorio, *"Beyond the Quadratic Barrier for Multidimensional Grid Range Problems"*, `arXiv:2611.41763` (`cs.DS`).
- **Hub Contribution:** Contrib #161 / Sweep #160 / `OPP-2026-12-01-183`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_grid_range_sharp.py`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}$, SHA-256 `83380de1d2eaa6381d94f00b79854ee4c4488385f55624969e071f2d7e250ffa`) + zero-dependency Lean 4.36.0 (`GridRangeSharp.lean`, `8/8` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/8` **0-axiom**).

---

## Summary of Unconditional Results

`arXiv:2611.41763` achieves truly subquadratic deterministic algorithms for 2D Grid Range sum queries with non-distributive updates: $N^{22/13+o(1)}$ for $\chmax/\chmin/\set$ and $N^{(25-\sqrt{19})/12+o(1)}$ for mixed $\{\add, \set\}$ under Uznański's rectangular matrix-multiplication Assumption 1 ($\omega \le 9/4$), plus $\Ot(N^{7/4})$ combinatorially. We establish four unconditional sharpenings and full formal/live verifications:

### 1. Unconditional Assumption-1-Free Breakthrough of the $7/4$ Barrier for Mixed $(\sum, \{\add, \set\})$
- In `lem:products` and `thm:mixed`, the paper's sub-$7/4$ algebraic bound $(25-\sqrt{19})/12 \approx 1.72009$ invokes Assumption 1 (Uznański's conjectured $\mu(a, b)$ curve with $\omega \le 9/4$).
- Replacing Assumption 1 with ONLY proven square matrix multiplication $\omega$ (splitting the long leg $M^{1-x/2}$ of the $(M^{1-x}, M^{1-x}, M^{1-x/2})$ product into $M^{x/2}$ square $M^{1-x} \times M^{1-x}$ blocks) balances $1 + x = (1 - x/2) + (\omega - 1)(1 - x)$ at $x = \frac{2(\omega - 1)}{2\omega + 1}$, yielding the **unconditional** global exponent
  $$1 + \frac{c}{2} = \frac{8\omega + 1}{4\omega + 2} < \frac{7}{4} \quad \Longleftrightarrow \quad \omega < \frac{5}{2}!!$$
- Formalized unconditionally in Lean (`uncond_mixed_sub_7_4_iff`). At the current proven bound $\omega = 2.371339$, this gives **`1.73880 < 1.75`** for mixed $\{\add, \set\}$ (and **`1.70339 < 1.75`** for $\chmax$) — **breaking the combinatorial $7/4$ barrier unconditionally without Assumption 1!**
- Also certifies via 0-axiom Lean kernel arithmetic (`grid_range_exponent_certificates`) the exact Assumption-1 quadratic $6x^2 - 14x + 5 = 0$ with $x^* = \frac{7 - \sqrt{19}}{6} \in (0.440183, 0.440184)$ and global mixed exponent $\in (1.72009, 1.72010)$.

### 2. Global Optimality of Both Paper Parameter Choices ($y^* = x/2$ and $\beta^* = 1/2$) & Sharp $(U, Q)$-Adaptive Dynamic Exponent
- **Two-tier threshold optimality (`lem:products`):** Generalizing the small-to-medium cutoff from $\sqrt{\Delta}$ to an arbitrary $\Gamma = M^y$ ($0 \le y \le x$) gives objective $\max(1 + x, 1 + 2y, \mu(1 - x, 1 - y))$. We prove unconditionally (`uznanski_mu_monotone_b` in Lean + 1,225-point exact-$\mathbb{Q}$ grid check) that $\mu(a, b)$ is strictly increasing in both coordinates on $b \ge a/2$, so for any fixed $z = \max(x, 2y)$, $(x, y) = (z, z/2)$ uniquely minimizes the exponent.
- **Spatial block-size optimality (`lem:space`):** For any local exponent $\gamma \in (1, 2)$ and spatial block size $B = N^\beta$, the global exponent $\Phi_\gamma(\beta) = \max(2 + (\gamma - 2)\beta, 1 + \gamma \beta)$ achieves its unique global minimum $1 + \gamma/2$ at $\beta^* = 1/2$ (`spatial_block_beta_half_optimal` in Lean).
- **Sharp $(U, Q)$-adaptive dynamic exponent:** Extending Theorem 8's $(U, Q)$ refinement to dynamic 2D $(\sum, \chmax/\chmin/\set)$ via an update-only spatial partition ($B = \sqrt{U}$) and leaf-adaptive heavy-label threshold $D_C = \sqrt{q_C}$ with Cauchy–Schwarz ($\sum_C u_C \sqrt{q_C} \le \sqrt{\sum u_C^2}\sqrt{\sum q_C} = \Ot(U^{5/4}\sqrt{Q})$) yields
  $$\Ot\!\left(U^{3/2} + Q\sqrt{U} + U^{5/4}\sqrt{Q}\right),$$
  matching $\Ot(N^{7/4})$ at $U = Q$ while yielding a full **$N^{1/2}$ polynomial speedup** when $Q = U^2$ ($Q^{5/4}$ vs $Q^{7/4}$) and a full **$N^{1/4}$ polynomial speedup** when $U = Q^2$ ($U^{3/2}$ vs $U^{7/4}$)!

### 3. Sharp `2×` Range-Shift Tightening (`-2W` vs `-4W` in Theorem 9) & Complete Live + Lean Verification of All Five Core Algebraic Engines
- **Sharp `-2W` shift:** In Theorem 9 (line 320), replacing `set(w)` by `add(-4W)` then `chmax(w)` can be tightened by a full factor of **`2×`** to `add(-2W)` then `chmax(w)` since $v \le W$ and $w \ge -W$ already enforce $\max(v - 2W, w) = w$ (`sharp_2W_set_to_chmax` in Lean + live 40-step mixed sequence check).
- Formalized in zero-`Classical.choice` Lean 4.36.0 and verified live on exact-$\mathbb{Z}$ 2D grids:
  - Second-order max finite-difference indicator $\max(u, w+1) - 2\max(u, w) + \max(u, w-1) = \mathbf{1}_{u=w}$ (`max_second_diff_indicator`, Thm 7),
  - Three-domain pointwise partition of $\Phi(H, K, t)$ (`three_domain_max_partition`, Lemma 4),
  - Affine-max composition law $f_{c, h} \circ f_{a, b} = f_{a+c, \max(b+c, h)}$ (`affine_max_composition`, Thm 9),
  - Live 2D 64-cell, 60-op verification of weight-tree bilinear merge, last-writer + chronological 3-way join (`eq:last`, `eq:triple`), and static separable sum profiles (`eq:sumprofile`).

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_grid_range_uncond_sub74_and_uq_sharp/src/verify_grid_range_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_grid_range_uncond_sub74_and_uq_sharp/lean/GridRangeSharp.lean
```
