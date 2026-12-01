# Sharp High-Temperature Thresholds (`4.55×`–`14.05×`), Chebyshev Extrapolation Base Collapse (`4 → 3`), and `2×` Bipartite Monomer–Dimer BP Radius Upgrade for Unbounded-Degree Counting

- **Target Paper:** Yitong Yin & Xinyuan Zhang, *"Deterministic Approximate Counting Beyond Bounded Degree"*, `arXiv:2611.41741` (`cs.DS`, `math.PR`).
- **Hub Contribution:** Contrib #162 / Sweep #161 / `OPP-2026-12-01-185`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_det_counting_unbounded_deg_sharp.py`, pure-stdlib zero-float exact $\mathbb{Q}$, SHA-256 `cfa2437d514a5d7fc477dac3b474ad558459f63b778d13de4b811bae94566f2d`) + zero-dependency Lean 4.36.0 (`DetCountingUnboundedDegSharp.lean`, `7/7` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/7` **0-axiom**).

---

## Summary of Unconditional Results

`arXiv:2611.41741` breaks the bounded-degree barrier in deterministic approximate counting, delivering $(n/\epsilon)^{O_\delta(1)}$ FPTASes for hardcore, zero-field Ising, and $q$-colorings up to uniqueness (and $n^{O(\lceil\lambda\rceil\log^2(n/\epsilon))}$ for monomer–dimer) via deterministic $L^2$-compressed recursion and analytic extrapolation. We establish three unconditional sharpenings that drastically shrink the paper's doubly-exponential extrapolation constants and double the monomer–dimer BP convergence radius on bipartite graphs:

### 1. `4.55×`–`14.05×` High-Temperature Threshold Upgrade (`Lemma 6`) & `9.09×`–`20×` Larger Extrapolation Seed Radius (`Theorem 1`)
- In `Lemma 6` (`lem:spin-field-stability`), the paper fixes $(R_*, B_*, c, \alpha) = (2, 2, 5, 1/100)$. For arbitrary $(R_*, B_*, c)$ with $R_* > 1, B_* > 1$, the induction holds whenever $R_*(e^{c\alpha} - 1) \le 1 - 1/B_*$ and $R_* B_* e^{c\alpha} \le c$, giving exact parametric ceiling $\alpha^*(R_*) = \max_{u > 0} \frac{u}{R_*}((1 + R_*) e^{-u} - R_*)$:
  - **At the paper's identical norm radius $R_* = 2$ (zero change to degree $D$):** choosing $(B_*, c) = (9/5, 22/5)$ proves unconditionally $\alpha = \mathbf{1/22 \approx 0.04545}$ (**`4.55×`** larger than `1/100`), while keeping `Lemma 5`'s contraction $\rho < 1/120 \ll 1/2$.
  - **At $R_* = 11/10$:** choosing $(B_*, c) = (12/5, 4)$ proves unconditionally $\alpha = \mathbf{1/10}$ (**`10.00×`** larger than `1/100`), approaching the exact universal ceiling $\alpha^*(1^+) > 0.14048$ (`14.05×`).
- **Doubly-exponential savings in `Theorem 1` (line 1048):** Because stage-1 degree scales as $d_1 = b^{N-1} L$ with $N \ge 1/r$, increasing the seed radius from the paper's $r = 1/2400$ (which already left a `2×` gap vs $1/1200$) to $r = \mathbf{1/264}$ at $R_* = 2$ (**`9.09×`** smaller $N$) or $r = \mathbf{1/120}$ at $R_* = 11/10$ (**`20.00×`** smaller $N$) cuts $b^{1/r}$ exponentially!

### 2. Chebyshev Extrapolation Base Collapse in `Lemma 7` (`4^{N-i} → 3^{N-i}`)
- In `Lemma 7` (`lem:extrapolation`), equally spaced nodes incur Runge Lebesgue growth $(4e)^{d_i} \approx 10.873^{d_i}$, forcing stage-degree ratio $b > 2 + \ln 4 \approx 3.386$ (hence integer $b = 4$).
- Replacing equally spaced nodes with **Chebyshev nodes** on $J_i = I_{i-1}$ slashes the off-interval growth base to $3 + 2\sqrt{2} < 5.83 < 6$ (`q_cheb = C/e^2 < 79/100 < 4/5`), lowering the minimum ratio to $1 + \ln(3 + 2\sqrt{2}) \approx 2.763 < 3$ so integer base **`b = 3`** (`d_i + 1 = 3^{N-i} L`, for $L \ge 15$) satisfies the exact induction at the paper's identical $N \ge 2e/\delta$, slashing the degree and oracle precision exponent by **`(4/3)^{N-1}`**!

### 3. `2×` Monomer–Dimer BP Convergence Radius Upgrade (`lambda < 1/2 → lambda < 1`) on All Bipartite Graphs + Lean 4.36.0 Formalization
- On every bipartite graph $G$ and every $\lambda > 0$, the alternating-path involution on $\mathcal{M}(G-u) \times \mathcal{M}(G-v) \hookrightarrow \mathcal{M}(G-u-v) \times \mathcal{M}(G)$ yields $Z_{G-u-v}(\lambda) Z_G(\lambda) \ge Z_{G-u}(\lambda) Z_{G-v}(\lambda)$ (verified across 40 bipartite graphs / `645` edge checks), hence $r_v \in [0, \lambda]$ is **nonnegative**.
- Plugging $r_v \in [0, \lambda]$ into Section 4's convex-combination maximum principle upgrades the paper's two-sided bound $\frac{x_v}{p_{G,v}} \in [1-\lambda, \frac{1}{1-\lambda}]$ ($|\delta_{G,v}| \le \frac{\lambda}{1-\lambda} < 1$ for $\lambda < 1/2$) to
  $$\frac{1}{1 + \lambda} \le \frac{x_v}{p_{G,v}} \le 1 + \lambda \quad\Longrightarrow\quad |\delta_{G,v}| \le \lambda < 1 \quad \forall\; 0 < \lambda < 1$$
  (`md_bipartite_upper_bound`, `md_bipartite_lower_bound`, `md_bipartite_delta_lt_one` in Lean; verified live up to $\lambda = 9/10$ where the paper's $\lambda/(1-\lambda) = 9$ diverges!), while documenting the minimal non-bipartite witness $C_3$ ($r_v(2) = -8/21 < 0$).
- Also formalized unconditionally in Lean 4.36.0 (`0 Classical.choice`): Proposition 4's greedy $L^2$ orthogonality telescoping identity (`compress_orthogonal_step_identity`) + live exact-$\mathbb{Q}$ Algorithm 1 run, Lemma 5's power-compression induction $\delta_j \le j 2^j \xi$ (`spin_seed_power_error_bound`), and Lemma 10's denominator contraction $1 - x \le (1 - A)^2$ (`md_local_denominator_contraction`).

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_det_counting_unbounded_deg_sharp/src/verify_det_counting_unbounded_deg_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_det_counting_unbounded_deg_sharp/lean/DetCountingUnboundedDegSharp.lean
```
