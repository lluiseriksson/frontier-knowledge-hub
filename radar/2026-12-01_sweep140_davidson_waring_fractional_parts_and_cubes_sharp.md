# Radar Sweep #140 — Linear Bounds, Small Fractional Parts, and Three Positive Cubes in Waring's Problem (`arXiv:2611.38306`)

- **Date:** 2026-12-01
- **Target Paper:** Morley Davidson, *"Linear bounds and restricted moments in Waring's problem"* (`arXiv:2611.38306`, 27 Nov 2026)
- **Contribution:** `#149` — [`contributions/2026-12-01_davidson_waring_fractional_parts_and_cubes_sharp/NOTE.md`](../contributions/2026-12-01_davidson_waring_fractional_parts_and_cubes_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-163`
- **Verification:**
  - Pure-stdlib zero-float Python verifier: `verify_davidson_waring_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `b9c54f4a382f02398a03d4e49ef39e5f1632f7ccb09fc11c07193c8c6490db19`)
  - Zero-dependency Lean 4.36.0 proof: `DavidsonWaringSharp.lean` (`8/8` theorems, `2/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.23s`)

## Core Findings & Unconditional Upgrades

1. **Complete Elimination of Davidson's `12.31k` Regime in `Theorem 8.2` (Uniform `12.04k` for ALL $k \ge 21$ + `12.037k` for Large $k$):**
   - Separate concavity of $F(x,y) = (1-\ell)(1-D(x)) - \ell D(y) - \frac{2}{12.04}xy$ reduces all $k \ge 30$ (under $t = \lfloor(3k+1)/4\rfloor, w = \lfloor 3k/2\rfloor$) to the 4 corners of $[\frac{11}{15},\frac{91}{120}] \times [\frac{89}{60},\frac{3}{2}]$, which together with 9 exact Taylor-14 certifications for $k \in \{21,\dots,29\}$ (`fractional_part_all_k21_cert`, 0-axiom Lean 4) proves $\min_{1\le n\le P}\|\alpha n^k\| \le P^{-1/(12.04k)}$ for **every** $k \ge 21$, and sharpens the large-$k$ bound to `12.037k`.
2. **Exact Closed-Form Cubic Gauss-Sum Identity & `16/11×` Prime-Tail Sharpening of `Proposition 10.1`:**
   - Newton's 6th power-sum identity (`newton_cubic_period_p6`) yields $M_p = p^5 + (p-1)(18p^2 + pL^2)$ and $\sigma_p = 1 + \frac{18p^2+pL^2+p+1}{p^2(p^2+p+1)} < 1 + \frac{22}{p^2}$ (`fermat_fourfold_22_tail_bound`, cutting Davidson's `32/p^2` by `16/11×` and dropping runtime from $O(p^2)$ to $O(\sqrt{p})$).
   - Reproduces Davidson's `prod_{p<=2000} sigma_p = 3.34949182`, extends exact interval evaluation to $p \le 20{,}000$, tightens $\mathfrak{S} < 3.36 \to \mathfrak{S} < 3.352$, and sharpens `Proposition 10.1` from `> 0.095` to `> 0.09507`.
3. **Unconditional Three Positive Cubes Upper Density `< 0.11683 → < 0.116734`:**
   - Certifies $0.118678 < \lambda = \Gamma(4/3)^3/6 < 0.1186795$ via exact zero-float log-convexity ($m=120{,}000$), reproduces Davidson's exact 34-digit fraction in `eq:c3:upper` identically, and extends the exact CRT distribution by `* 61 * 67` (`260,983` states) proving $\limsup R(A)/A < 0.116734$ (`0.11673327...`).
4. **Zero-`Classical.choice` Formalization of Algebraic Core:**
   - Formalizes `newton_cubic_period_p6`, `fermat_fourfold_22_tail_bound`, `exponent_pair_D_invariant`, `mobius_AB_det_pm1`, `dyadic_obstruction_8k_dvd_2powk`, `k_ge_30_rounding_box`, `fractional_part_all_k21_cert` (0-axiom), and `sigma3_and_cor92_kernel_cert` (0-axiom: $\sigma_3 = 70/39$, $e^{C_\infty}-1 < 964$).
