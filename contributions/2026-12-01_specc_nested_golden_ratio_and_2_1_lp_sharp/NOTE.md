# Resolving Nested Approximability of Soft-Penalized ECC (Exact Golden-Ratio Threshold $\varphi$, $t=3$ Exact $2$-Approx, Randomized $e < 3$), `(2, 1)`-Bicriteria LP Rounding Upgrade, and Proof Repairs

- **Target Paper:** Abhinav Sairam, Srikar Yalam, & Nate Veldt, *"Edge-Colored Clustering with Soft-Penalized Node Deletions"*, `arXiv:2611.41816` (`cs.DS`, `cs.DM`, `cs.SI`).
- **Hub Contribution:** Contrib #160 / Sweep #159 / `OPP-2026-12-01-182`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_specc_nested_sharp.py`, pure-stdlib zero-float exact $\mathbb{Q}$, SHA-256 `61f52447112bb16696f3b569aa9c0e7cb7c2c764012cb396e1eefb4197afb5ba`) + zero-dependency Lean 4.36.0 (`SPECCNestedSharp.lean`, `8/8` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4/8` **0-axiom** + `1/8` `[propext]`-only).

---

## Summary of Unconditional Results

`arXiv:2611.41816` introduces Soft-Penalized Edge-Colored Clustering (`SPECC`), presents LP-rounding approximations (`2` in Alg 1, `2 - 2/k` in Alg 2), and introduces nested $p$-approximations (`Property 1`) across increasing node-deletion penalties $\gamma_1 < \dots < \gamma_t$, leaving explicitly open on line 490 (*"It is also not obvious a priori whether such an algorithm is guaranteed to exist for different values of $p$, even if we allow unlimited compute time"*) what values of $p$ are even information-theoretically achievable. We resolve this question sharply and strengthen both the LP rounding and the proofs:

### 1. Resolving the Paper's Open Question on Nested Approximability (Line 490)
- **Unconditional Golden-Ratio Information-Theoretic Lower Bound ($p \ge \varphi = \frac{1+\sqrt{5}}{2}$):** On a 2-vertex, 3-edge, **2-color** `SPECC` instance ($u$ with $w(u)=1$, heavy $v$, red $r_1$ of weight $A$, blue $b_1$ of weight $B$, heavy blue $b_2$; bad triplets $\{u, r_1, b_2\}$ and $\{v, r_1, b_1\}$) with just $t = 2$ thresholds $\gamma_1 \ll B, \gamma_2 \gg A$, EVERY nested feasible pair $(D_E^{(1)}, D_V^{(1)}), (D_E^{(2)}, D_V^{(2)})$ — **even with unlimited compute time** — must either include $r_1 \in D_E^{(1)}$ (ratio $\ge A/(B + \gamma_1)$) or include $\{r_1, b_1\} \subseteq D_E^{(2)}$ (ratio $\ge (A + B)/A = 1 + B/A$). Taking Fibonacci ratios $A/B = F_{m+1}/F_m \to \varphi$ proves **NO nested $p$-approximation exists for ANY $p < \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618034$** (`nested_t2_golden_ratio_lower_dichotomy`, 0-axiom Lean proof + exact brute-force verification up to `25840000000/15970000001 > 1.6180`).
- **Join-Feasibility Closure Lemma & Matching Upper Bounds:** For ANY two feasible solutions $(D_E^{(1)}, D_V^{(1)})$ and $(D_E^{(2)}, D_V^{(2)})$ to `B3UHVC` / `SPECC`, their join $(D_E^{(1)} \cup D_E^{(2)},\; D_V^{(1)} \cap D_V^{(2)})$ is ALWAYS feasible (`join_feasibility_closure`, 0-axiom Lean proof). With an exact oracle ($\alpha = 1$), Prefix-Join yields:
  - **$t = 2$:** **Exact tight matching deterministic nested $\varphi$-approximation** — choosing the better of $(S_1, S_1 \vee S_2)$ and $(S_2, S_2)$ gives worst-case ratio $\min(1 + o_1/o_2,\; o_2/o_1) \le \varphi$ (`nested_t2_golden_ratio_upper` in Lean)!
  - **$t = 3$:** **Exact deterministic nested $2$-approximation** — choosing the best of the 3 checkpoint schedules $\{2,3\}, \{1,2,3\}, \{1,3\}$ guarantees ratio $\le 2$ for ALL $0 < o_1 \le o_2 \le o_3$ (tight at $(1, 2, 3)$; `nested_t3_exact_2_approx` in Lean + `8,520`-point exact-$\mathbb{Q}$ grid verification)!
  - **All $t \ge 1$:** Randomized-shift Prefix-Join at geometric base $\beta = e$ achieves expected nested **$e \approx 2.71828 < 3$** (beating `CoverNested`'s factor `3` for arbitrary $t$!).

### 2. `(2, 1)`-Bicriteria Upgrade of Algorithm 1 & Hybrid `2 - max(2/k, theta)` Beating Algorithm 2
- **2× Node-Cost Factor Collapse in Algorithm 1:** Theorem 3 (line 310) dropped the $+y_v$ term in Observation 2(a) ($x_v^c + x_v^d \ge 1 + y_v$), settling for `(2, 2)` rounding ($\rho \sim \mathrm{Unif}[0, 1/2)$). Retaining $+y_v$ proves that drawing $\rho \sim \mathrm{Unif}(0, 1)$ and setting $D_E = \{e : x_e^* \ge \rho/2\}$, $D_V = \{v : y_v^* \ge 1 - \rho\}$ directly on LP (4) (`eq:specclp`) is **ALWAYS feasible** (`upgraded_alg1_2_1_feasibility` in Lean) and achieves the asymmetric **`(2, 1)`-bicriteria guarantee**:
  $$\mathbb{E}[\mathrm{cost}] \le 2\,\mathrm{LP}_E + 1\,\mathrm{LP}_V = (2 - \theta)\,\mathrm{OPT}_{\mathrm{LP}}, \qquad \theta := \frac{\gamma \sum_v w(v) y_v^*}{\mathrm{OPT}_{\mathrm{LP}}}.$$
- **Strictly Beating Algorithm 2 (`2 - 2/k`) on Node-Heavy Instances:** Taking the better of Algorithm 2 and our `(2, 1)`-upgraded Algorithm 1 gives unconditional ratio
  $$2 - \max\left(\frac{2}{k},\; \theta\right),$$
  strictly beating `thm:better`'s $2 - 2/k$ whenever $\theta > 2/k$ (verified via exact piecewise-constant integration at $k = 5, \theta = 5/6$: ratio **`7/6 = 1.1667`** vs Algorithm 2's **`8/5 = 1.6000`**, collapsing to **`1.00`** as $\theta \to 1$ even for arbitrary $k$!). Moreover, for $k = 2$, $2 - 2/2 = 1$ proves LP (4) has exact integrality gap `1`.

### 3. Four Proof Repairs & Live Exact `CoverNested` / Algorithm 4 Verification
- **Observation 1 (`obs:same`, line 233) Proof Repair:** The proof falsely claims every simple $T_i$–$T_j$ path in the NWMC graph has length 4 ($T_i - e - v - f - T_j$); in fact arbitrarily long simple paths $T_i - e_1 - v_1 - \dots - e_m - T_j$ exist. We prove the true equivalence mechanism via the **Discrete Color-Transition Lemma** (`discrete_color_transition`, 0-axiom Lean proof): any path from color $i$ to color $j \neq i$ contains an adjacent color transition $(e_r, v_r, e_{r+1})$ with $\ell(e_r) \neq \ell(e_{r+1})$, whose bad-triplet constraint dominates the path constraint under $x \ge 0$.
- **Additional repairs:** (i) Theorem 3 line 310 — removes the erroneous $+\frac{1}{2}$ term breaking the feasibility contradiction; (ii) Theorem 2 lines 264/276 — resolves the $x_v/y_v$ mix-up; (iii) Theorem 6 line 584 — restores the missing $w_b$ factor ($s_b < \gamma_i w_b \le \gamma_j w_b$; `cover_nested_blue_monotone_repaired` in Lean).
- **Live exact-$\mathbb{Q}$ Algorithm 4 verification:** Certifies feasibility, strict nestedness, dual lower bound, and $\le 3\,\mathrm{OPT}_i$ across 6 thresholds on a 5-vertex, 7-edge, 3-color instance (`max_ratio = 5/3 <= 3`), plus exact ratio-3 tightness (`cost = 3, OPT = 1`).

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_specc_nested_golden_ratio_and_2_1_lp_sharp/src/verify_specc_nested_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_specc_nested_golden_ratio_and_2_1_lp_sharp/lean/SPECCNestedSharp.lean
```
