# Exact Closed-Form Phase-2 Minimum, 3-Item Hard-Instance Upper Bound (`< 0.71705`), and Tightened Finite-$n$ Bounds for Mean-Only Prophet Secretary (`arXiv:2611.40741`)

- **Target Paper:** Dongchen Li, *"Breaking $0.70$ in Prophet Secretary Using Only the Mean: A Simple Two-Stage Running-Max Algorithm and Precommitted Limits"* (`arXiv:2611.40741`, `cs.DS / cs.GT`, 2026).
- **Hub Contribution:** `#169` (`Sweep #172`, `OPP-2026-12-01-196`).
- **Verification Floor:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_prophet_secretary_mean_only_sharp.py` (`OVERALL: ALL PASS`, `SHA-256 = 17b5fda5f2c0047761a4f9967e936f38037bb9781310313972a60fc764e20958`).
  - Zero-dependency Lean 4.36.0 proof: `lean/ProphetSecretaryMeanOnlySharp.lean` (`8/8` theorems, `-DwarningAsError=true`, `EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1/8` strictly 0-axiom).

---

## Summary of Unconditional Sharpenings

| Result in `arXiv:2611.40741` | Original Bound / Method | Our Unconditional Sharpening | Gain / Impact |
|---|---|---|---|
| **Proposition 4.2 (Case $A = \emptyset$, lines 406–418)** | `20,100` outward-rounded IEEE-754 interval cells certifying $\min G_{\mathrm{P2}} \ge 0.720792$ | **Exact closed-form global minimum** via $\partial G_{\mathrm{P2}}/\partial s^* < 0$ & $dG_{\mathrm{P2}}(1-x, 1)/dx < 0$: $\min G_{\mathrm{P2}} = G_{\mathrm{P2}}(21/25, 1) = \mathbf{11289/15625 = 0.722496}$ (`prop42_partial_s_strictly_negative`, `prop42_boundary_s1_derivatives_negative`) | **`+0.001704` strictly sharper**, eliminates all **`20,100` floating-point cells** (zero floats!) |
| **Section 7 Empirical Upper Bound on $\TWR(\theta, 21/25)$ (lines 668–671)** | Monte Carlo ($10^5$ trials): `0.71868 ± 0.00070` (*"may lie near 0.718"*) | **Exact rational 3-item upper bound** ($x_1 = 211/400$, $x_2 = 897/2000$, rare jump $H_\varepsilon$): $\lim_{\varepsilon\to 0^+} \mathbb{E}[\TWR]/\mathbb{E}[X^*] = G(3/10, 21/50) = \mathbf{71704823/100000000 = 0.71704823 < 0.718}$ | **100% rigorous zero-float theorem** strictly below `0.718`, already at $n = 3$ |
| **Theorem 6.2 (Randomized Regular Precommitted Upper Bound, line 628)** | $\mathbb{E}[\ALG] \le R_{a,v,p}(U, S) + \frac{2}{n-1} + \frac{\varepsilon}{1-\varepsilon}$ | Exact cancellation $p(a-v) + (1-M) = 1 - v \le 1$ and $M(1-M) \le 1/4$ give **$\frac{1-v}{n-1} + \frac{\varepsilon}{4(1-\varepsilon)}$** (`rand_ub_2x_and_4x_tight_errors`, `rand_ub_global_midpoint_concavity`) | **`2×` tighter** in $1/(n-1)$ and **`4×` tighter** in $\varepsilon/(1-\varepsilon)$ |
| **Core Proof Architecture (Thm 3.3, Lem 3.4, Eq. `bucket-id`)** | Prose proofs & floating-point audit | Formalized in zero-`Classical.choice` Lean 4.36.0 (`loo_core_induction_and_deletion`, `coord_mono_boundary_gluing`, `bucket_geom_sum_identity`) | `102` exact LOO checks + `18` exact bucket-identity checks |

---

## Reproduction

```bash
python -W error contributions/2026-12-01_prophet_secretary_mean_only_sharp/src/verify_prophet_secretary_mean_only_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_prophet_secretary_mean_only_sharp/lean/ProphetSecretaryMeanOnlySharp.lean
```
