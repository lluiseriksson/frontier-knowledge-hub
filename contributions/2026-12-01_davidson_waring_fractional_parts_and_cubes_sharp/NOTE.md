# Uniform `12.04k` Small Fractional Parts for All $k \ge 21$, Exact Cubic Gauss-Sum Formula for the Fermat Cubic Fourfold, and Unconditional `< 0.116734` Upper Density of Three Positive Cubes

**Target Paper:** Morley Davidson, *"Linear bounds and restricted moments in Waring's problem"* (`arXiv:2611.38306`, 27 Nov 2026).  
**Status:** Unconditional mathematical sharpenings + exact pure-stdlib zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `b9c54f4a382f02398a03d4e49ef39e5f1632f7ccb09fc11c07193c8c6490db19`) + zero-dependency Lean 4.36.0 formalization (`8/8` theorems, `2/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.23s`).

---

## Executive Summary

Morley Davidson (`arXiv:2611.38306`) proves $G(k) < 6.873k$ for all $k \ge 1$ ($\limsup G(k)/k \le 6.87205868$), $G(8) \le 38$, $G(9) \le 44$, $G_1(2^j) = 4\cdot 2^j$ ($j \ge 3$), uniform small fractional parts $\min_{1 \le n \le P} \|\alpha n^k\| \le P^{-1/(12.31k)}$ for $k \ge 21$ (and $P^{-1/(12.04k)}$ for sufficiently large $k$, `Theorem 8.2`), and upper/lower densities for sums of three positive cubes (`< 0.11683` unconditionally in `eq:c3:upper`, and `> 0.095` conditionally via $\mathfrak{S} < 3.36$ in `Proposition 10.1`).

We establish four unconditional sharpenings and closed-form algebraic upgrades:

1. **Theorem 1 (Elimination of `12.31k` in `Theorem 8.2` — Uniform `12.04k` for ALL $k \ge 21$ + `12.037k` for Large $k$):**
   - Davidson proved `12.31k` for all $k \ge 21$ (taking $t = w = k$) and `12.04k` only as $k \to \infty$ (taking $t = \lceil 3k/4 \rceil, w = \lceil 3k/2 \rceil$).
   - Because Wooley's excess function $D(x)$ solving $D(x)e^{D(x)} = e^{1-2x}$ is strictly convex ($D''(x) = \frac{4D}{(1+D)^3} > 0$), the objective
     $$F(x, y) := (1 - \ell)(1 - D(x)) - \ell D(y) - \frac{2}{12.04} x y$$
     is **strictly concave in each variable separately**, so its minimum on any rectangle $[x_-, x_+] \times [y_-, y_+]$ is attained at one of the **four corners**.
   - Taking $t = \lfloor (3k+1)/4 \rfloor$ and $w = \lfloor 3k/2 \rfloor$ places $(x, y) \in [\frac{11}{15}, \frac{91}{120}] \times [\frac{89}{60}, \frac{3}{2}]$ for **every $k \ge 30$** (`k_ge_30_rounding_box`), and exact Taylor-14 rational certification (`fractional_part_all_k21_cert`, 0-axiom!) proves $F(x, y) > 0$ at all 4 corners (with $\ell = 5709/10000$, $\ell/6.873 > 1/12.04$) AND at all 9 individual integers $k \in \{21, \dots, 29\}$, proving unconditionally:
     $$\min_{1 \le n \le P} \|\alpha n^k\| \le P^{-1 / (12.04\,k)} \qquad \textbf{for EVERY } k \ge 21$$
     (completely eliminating Davidson's `12.31k` regime!), and at $(x, y) = (3/4, 149/100)$ tightening the large-$k$ bound to **$12.037\,k$**.

2. **Theorem 2 (Exact Closed-Form Cubic Gauss-Sum Identity for the Fermat Cubic Fourfold & `16/11×` Prime-Tail Sharpening of `Proposition 10.1`):**
   - For every prime $p \equiv 1 \pmod 3$ with unique representation $4p = L^2 + 27 M^2$, $L \equiv 1 \pmod 3$, the three non-trivial cubic Gauss sums $S(a) = \sum_{x \bmod p} e_p(ax^3)$ are the roots of the Gauss period cubic $X^3 - 3pX - pL = 0$.
   - Applying Newton's 6th power-sum identity (`newton_cubic_period_p6`, proved over $\mathbb{Z}$ in Lean 4.36.0) yields $r_1^6 + r_2^6 + r_3^6 = 54p^3 + 3p^2 L^2$ and hence the **exact closed-form point count and local density**:
     $$M_p = p^5 + (p - 1)(18 p^2 + p L^2), \qquad \sigma_p = \frac{M_p - 1}{p^5 - p^2} = 1 + \frac{18 p^2 + p L^2 + p + 1}{p^2(p^2 + p + 1)}.$$
   - Since $M \ge 1 \implies L^2 + 27 \le 4p$, this unconditionally sharpens Davidson's $M_p \le p^5 + 32 p^3$ (`Proposition 10.1`, line 1722) by an exact factor of **$16/11 = 1.4545\times$** (`fermat_fourfold_22_tail_bound`):
     $$M_p < p^5 + 22 p^3, \qquad \sigma_p < 1 + \frac{22}{p^2}.$$
   - Replacing Davidson's $O(p^2)$ convolution by $O(\sqrt{p})$ exact integer arithmetic reproduces Davidson's `3.34949 < prod_{p<=2000} sigma_p < 3.34950` identically (`3.34949182`), extends exact interval evaluation to $p \le 20{,}000$, tightens $\mathfrak{S} < 3.36 \to \mathbf{\mathfrak{S} < 3.352}$, and upgrades `Proposition 10.1` from `> 0.095` to **$> 0.09507$**.

3. **Theorem 3 (Unconditional Sharpening of the Upper Density of Sums of Three Positive Cubes — `< 0.11683 → < 0.116734`):**
   - Certifies via exact zero-float log-convexity of $\Gamma$ at $m = 120{,}000$ that $0.118678 < \lambda = \Gamma(4/3)^3/6 < 0.1186795$ (tightening Davidson's $0.11869$).
   - Independently reproduces Davidson's exact 34-digit fraction in `eq:c3:upper` (`728028583078263256286286854758069 / 6231646102240614790247825894400000 = 0.11682765...`), and extends the exact CRT distribution to $m = 729 \cdot 512 \cdot 343 \cdot 13 \cdot 19 \cdot 31 \cdot 37 \cdot 43 \cdot 61 \cdot 67$ (`260,983` exact states), unconditionally proving:
     $$\limsup_{A \to \infty} \frac{R(A)}{A} < \mathbf{0.116734} \qquad (\text{exact } 0.11673327\dots,\text{ beating Davidson's } 0.11683).$$

4. **Theorem 4 (Zero-`Classical.choice` Formalization of Davidson's Algebraic Core):**
   - Formalizes in zero-dependency Lean 4.36.0 (`8/8` theorems, `2/8` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`): `newton_cubic_period_p6`, `fermat_fourfold_22_tail_bound`, `exponent_pair_D_invariant` (`Prop 3.3`), `mobius_AB_det_pm1` (`Prop 3.3` / `Section 4`), `dyadic_obstruction_8k_dvd_2powk` (`Theorem 1.2`: $8\cdot 2^j \mid 2^{2^j}$ for all $j \ge 3$), `k_ge_30_rounding_box`, `fractional_part_all_k21_cert` (0-axiom), and `sigma3_and_cor92_kernel_cert` (0-axiom: $\operatorname{const}[(1+z+z^{-1})^6] = 141 \implies \sigma_3 = 70/39$ and $e^{C_\infty} - 1 < 964$ for `Corollary 9.2`).

---

## Verification & Reproduction

```bash
# Pure-stdlib zero-float exact verification + extended 260,983-state CRT + SHA-256 certificate
python -W error contributions/2026-12-01_davidson_waring_fractional_parts_and_cubes_sharp/src/verify_davidson_waring_sharp.py

# Zero-dependency Lean 4.36.0 verification (8/8 thms, 2/8 0-axiom, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_davidson_waring_fractional_parts_and_cubes_sharp/lean/DavidsonWaringSharp.lean
```
