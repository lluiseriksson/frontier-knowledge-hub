# Forensic Machine-Checked Audit of Fan–Chen's Proof of the 1988 Manickam–Miklós–Singhi Conjecture, Sharp Lower Bound $C_{\mathrm{opt}} \ge \frac{209}{34}$, and First Explicit Effective Stability Constants ($C_{\mathrm{Bern}} = 201$, $C_{\mathrm{eff}}(k \ge 7) = 1201$)

**Author:** Lluis Eriksson (`editor@airr.science`)  
**Date:** 2026-12-01  
**Contribution:** #64 (Sweep #55, `OPP-2026-12-01-72`)  
**Primary Frontier Target:** L. Fan & Y. Chen, *A proof of the Manickam–Miklós–Singhi conjecture*, [`arXiv:2611.41040v1`](https://arxiv.org/abs/2611.41040v1) (2026-11-30), resolving the 1988 Manickam–Miklós–Singhi (MMS) conjecture ($n \ge 4k$) and the Milojević–Sudakov weighted Bernoulli sum conjecture for $0 < p \le 1/4$.  
**License:** CC-BY-4.0 (note & exposition); MIT (Python verifier & Lean 4.36.0 kernel).

---

## Executive Summary & Honest Scope

Fan & Chen ([`arXiv:2611.41040v1`](https://arxiv.org/abs/2611.41040v1)) announced a complete resolution of the 38-year-old Manickam–Miklós–Singhi conjecture (Theorem 1.1: $|\mathcal{G}| \ge \binom{n-1}{k-1}$ for all $n \ge 4k$, equality iff $\mathcal{G} = \mathcal{S}_1$) together with a quantitative stability theorem (Theorem 1.2: $|\mathcal{G} \triangle \mathcal{S}_1| \le C(|\mathcal{G}| - \binom{n-1}{k-1})$) and applications to hypergraph fractional matchings (Corollary 4.1) and weighted Bernoulli sums / Milojević–Sudakov for $0 < p \le 1/4$ (Corollary 4.2).

However, two major formal/quantitative gaps remained in `2611.41040v1`:
- **Gap 1 (Uncertified Computer Calculations):** The heart of the proof — Lemma A.1 (`lem:moment-comparison`, L1657–1668) asserting $F(v, a) > 0$ on the trapezoid $[0, 1/7] \times [3/11, 9/(16+9v)]$, where $\min F \approx +0.0006076$ is razor-thin — was stated solely as *"An exact computer calculation verifies that $F(v,a) > 0$ throughout this region"* with no certificate, code, or formal proof (similarly for Proposition 2.3's four polynomials at $k \ge 8$ and the three small-$k$ equality checks $(17,4), (21,5), (25,6)$, where $(17,4)$ has margin $+0.000758$).
- **Gap 2 (Non-Constructive Compactness Constant $C$):** Theorem 1.2 was proved purely by compactness/contradiction ($c/b \to 1$ along a convergent subsequence), yielding **no explicit value** of $C$ in Theorem 1.2, Corollary 4.1, or Corollary 4.2, and no lower bound on $C_{\mathrm{opt}}$.

This contribution closes **both** gaps completely:

1. **Theorem 1 (First Zero-Dependency Lean 4.36.0 Machine-Checked Audit of ALL Uncertified Claims in `2611.41040v1`):**
   - **Lemma A.1 (`fan_chen_lemma_a1_2d_bernstein_positivity`):** Under the exact trapezoid map $v = u/7$, $a = \frac{336+27u+(357-27u)w}{11(112+9u)}$ ($(u, w) \in [0, 1]^2$), the miracle cancellation $7(9 - 16a - 9va) = \frac{3}{11}(119 - 9u)(1 - w)$ reduces $F(v, a) > 0$ to an exact degree-$(18, 7)$ integer polynomial
     $$P_{A1}(u, w) = 121\, L_c(u, w)^3 - 252(7-u)\,D_a(u)\,B_c(u, w)\,D_c(u, w)^2\,(119 - 9u)^2(1 - w)^2.$$
     Splitting ONLY into the **2 dyadic sub-rectangles** $w \in [0, 1/2]$ and $w \in [1/2, 1]$, every single one of the $19 \times 8 = 152$ integer 2D barycentric coefficients on **both** pieces is strictly positive — certified directly in Lean 4.36.0 (`0 sorry`, `0 Classical.choice`, `9.37s` total file compile).
   - **Proposition 2.3 (`fan_chen_prop23_all_k_ge_8`):** All four cleared univariate numerators ($tQ/2 - P$, $\frac{4}{9}(1 - t/2) - P$, $J(1/2)$, $J(7/10)$ at $t = 41/54$) proved strictly positive for **every** integer $k \ge 8$. (Forensic tightness note: $t = 41/54$ has zero asymptotic slack in $tQ/2 - P \to 0$; even $t = 77/100$ already breaks $J(1/2)$ and $J(7/10)$.)
   - **Small-$k$ Equality Cases (`fan_chen_small_k_equality_certs`, literally 0 axioms!):** All 12 exact rational inequalities for $(n, k) \in \{(17,4), (21,5), (25,6)\}$ kernel-verified via `decide`.
   - **Lemmas 2.2, 2.4, & $H_0$-Exclusion (`fan_chen_lemmas_22_24_h0_all_k`):** All three universal bounds ($12k^2+29k-81 > 0$ for $k \ge 2$, $21k^2-127k-79 > 0$ for $k \ge 7$, $4 > 4v+79v^2+21v^3$ on $[0, 1/7]$) formally proved.
   - **Audit Verdict:** Every algebraic and computational claim in `arXiv:2611.41040v1` passes exact forensic verification.

2. **Theorem 2 (Sharp Exact Lower Bound $C_{\mathrm{opt}} \ge \frac{209}{34} \approx 6.147059$ on the Optimal MMS & Bernoulli Stability Constant):**
   For every $k \ge 4$ at $n = 4k + 1$, the zero-sum 4-negative-weight sequence $(4^{4k-3}, -(4k-3)^4)$ has nonnegative family $\mathcal{G} = \binom{[4k-3]}{k}$, exact $b = \binom{4k}{k-1} - \binom{4k-4}{k-1}$, exact $c = \binom{4k-4}{k}$, and exact closed-form stability ratio (`mms_stability_sharp_lower_bound_209_34_all_k`):
   $$C_4(k) = \frac{c + b}{c - b} = \frac{418 k^4 - 735 k^3 + 320 k^2 + 15 k - 18}{(4k - 3)(k - 1)(17 k^2 + 11 k - 6)} \uparrow \mathbf{\frac{209}{34}} \quad (k \to \infty),$$
   strictly increasing for all $k \ge 4$, with the exact limit $\frac{209}{34}$ attained directly at $p = 1/4$ by $Y = 1 - \varepsilon - (B_2 + B_3 + B_4 + B_5)$ with $a_1 = 0$ ($\Pr(E) = (3/4)^4 = 81/256$).

3. **Theorem 3A (First Explicit Effective Stability Constant $C_{\mathrm{Bern}} = \mathbf{201}$ for Weighted Bernoulli Sums / Milojević–Sudakov, Corollary 4.2, ALL $0 < p \le 1/4$):**
   Replacing Fan–Chen's non-constructive compactness proof at $v \to 0$ with $\varepsilon = 1/100$ ($t = 101/100$, $\kappa = 87/50 < \frac{7916}{4545}$) and optimal exchange shift $h = Q/t$:
   - Exact $H_0 = 1/3$ disjoint-$w$ exclusion ($w_{\mathrm{up}} = \frac{303}{796}$);
   - Exact denominator-free degree-6 polynomial `bernoulli201Poly` strictly positive on ALL of $a \in [1/3, 50/87]$ via **only 2 dyadic barycentric sub-intervals** (`mms_bernoulli_explicit_stability_201`).
   Hence for every $0 < p \le 1/4$ and centered weighted Bernoulli + Gaussian sum $Y = \sum_j a_j(B_j - p) + \sigma Z$,
   $$\Pr\big(E \triangle \{B_1 = 1\}\big) \le \mathbf{201}\,\big(\Pr(E) - p\big).$$

4. **Theorem 3B (First Uniform Explicit Effective Stability Constant $C_{\mathrm{eff}}(k \ge 7) = \mathbf{1201}$ Across ALL $k \ge 7, n \ge 4k$, Plus $C = 41$ for $n \ge \max(5k, 35)$ and $C_2 \le 7$ for $k = 2, n \ge 8$):**
   - **Regime $n \ge \max(5k, 35)$ (all $k \ge 2$):** Since $g(n-k, k) \ge \binom{n-k-1}{k-1}$ (`ratio = 1`), Proposition 2.1 + disjoint-$w$ exclusion yields **`C = 41`** ($\varepsilon = 1/20$) in one line (`mms_regime_5k_stability_41_and_k2_bound_7`).
   - **Regime $n = 4k$ (all $k \ge 7$):** Since $k \mid 3k$, Lemma 4.1 gives $g(3k, k) \ge \binom{3k-1}{k-1}$ (`ratio = 1`), forcing $\hat{\beta} > 2.81 \gg \kappa(v)$.
   - **Regime $4k + 1 \le n < 5k$ (all $k \ge 7$, $0 \le v \le 1/7$):** At $\varepsilon = 1/600$ ($C_{\mathrm{eff}} = \mathbf{1201}$), setting $\kappa(v) = \frac{1771}{1000} + \frac{99}{100} v$ and $X_c = Q/t + \frac{7}{48}\big(\frac{2}{3}(a - \frac{5}{6}v) - \frac{1}{9}\big)$, Lean 4 certifies $\kappa(v) \le k_1(v)$, $\kappa(v)/((4+v)(3+v)) \ge 7/48$, and strict $H_0$-exclusion across all $v \in [0, 1/7]$ (`mms_uniform_k_ge_7_stability_1201_bounds`), while exact-$\mathbb{Q}$ 2D Bernstein certifies strict positivity of the cleared degree-$(18, 7)$ polynomial $P_{600}(u, w) > 0$ on ALL of $[0, 1]^2$ in **only 4 dyadic sub-rectangles** (`MOD5`).
   - **Small $k$:** $k = 1$ gives $C = 1$ ($b = 0$); $k = 2$ ($n \ge 8$) admits an elementary 5-line proof of **$C_2 \le 7$** (`mms_regime_5k_stability_41_and_k2_bound_7`, via $c \ge \binom{b}{2}$ for $b \ge 4$ and $c \ge n - 2 - b$ for $b \le 3$); and on the remaining finite pocket $3 \le k \le 6, 4k \le n \le 34$, $c - b \ge 1$ (Theorem 1.1) with $b \le \binom{33}{5} = 237{,}336$ immediately gives an explicit finite ceiling $C_{\mathrm{global}} \le 474{,}673$ (eliminating compactness completely, while achieving $C \le 1201$ for all $k \ge 7$ and $C \le 201$ in the Bernoulli limit).

---

## Reproducible Verification

- **Python zero-float exact verifier:** [`src/verify_mms_audit_and_stability.py`](src/verify_mms_audit_and_stability.py)
  - Command: `python -W error contributions/2026-12-01_mms-conjecture-formal-audit-and-effective-stability/src/verify_mms_audit_and_stability.py`
  - Result: `AST_AUDIT: 0/0/0 PASS`, 5/5 verification modules PASS, `SHA256-16: daf11707000b2ba6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 zero-dependency kernel:** [`lean/MMSAuditStability.lean`](lean/MMSAuditStability.lean)
  - Command: `lean -DwarningAsError=true contributions/2026-12-01_mms-conjecture-formal-audit-and-effective-stability/lean/MMSAuditStability.lean`
  - Result: `EXIT=0` in `9.37s`, 8/8 headline theorems proved, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`fan_chen_small_k_equality_certs` literally 0 axioms; all others `[propext, Quot.sound]`).
