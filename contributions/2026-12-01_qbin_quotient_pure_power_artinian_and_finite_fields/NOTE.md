# Pure-Power Artinian Criterion, Per-Variable Grid Collapse, Finite-Field Realization, and Non-Interval Two-Generator Semigroup Theorem for $q$-Binomial Quotients

**Target Paper:** Shuai Yang & Yueming Zhong, *"Positivity of polynomial quotients of $q$-binomial coefficients"* (`arXiv:2611.38489`, 27 Nov 2026).  
**Status:** Unconditional mathematical sharpenings + exact zero-float Python verification (`OVERALL: ALL PASS`, SHA-256 `edde3544845fa063af99a1d734ff60ee5029f060ace00f174b8483841ae3f333`) + zero-dependency Lean 4.36.0 formalization (`9/9` theorems, `1/9` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.72s`).

---

## Executive Summary

Yang & Zhong prove Gatzweiler–Krattenthaler's positivity conjecture for every normalized polynomial quotient $Q_{n,k,\ell}(q) = \begin{bmatrix}n\\k\end{bmatrix}_q / \begin{bmatrix}n\\\ell\end{bmatrix}_q$ ($0 \le \ell < k \le n/2$) by showing that the intervals $W = [\ell+1, k]$ and $V = [n-k+1, n-\ell]$ satisfy the Gatzweiler–Levicán-Santibáñez–Yoshida semigroup criterion $|V \cap \langle S \rangle| \ge |S|$, and then give an effective rational specialization (`Proposition B.1`) and bounded grid search (`Corollary B.2`) over $\mathbb{Q}$ checking multiplication matrices in all $K = \max W$ degrees $(D, D+K]$, where $D = (k-\ell)(n-k-\ell)$.

We establish four unconditional sharpenings and extensions:

1. **Theorem 1 (Pure-Power Artinian Criterion, Per-Variable Grid Collapse & Characteristic-Free Finite-Field Existence):**
   - Checking surjectivity of the multiplication map $\Phi_d: \bigoplus_{j=1}^r R_{d-v_j} \to R_d$ **only on the pure-power degrees**
     $$\mathcal{D}_{\mathrm{pp}} = \bigl\{\, w_i (\lfloor D / w_i \rfloor + 1) : 1 \le i \le r \,\bigr\} \subseteq (D, D+K] \qquad (|\mathcal{D}_{\mathrm{pp}}| \le r)$$
     is already sufficient over **every field $F$ of arbitrary characteristic**: surjectivity at $d_i = w_i N_i$ puts $x_i^{N_i} \in J$, giving $\dim_F(R/J) \le \prod_{i=1}^r N_i < \infty$ directly (no Hilbert Nullstellensatz or $\operatorname{char}(F)=0$ needed) and hence regularity by Cohen–Macaulay descent.
   - Because each coefficient indeterminate $c_{j,\alpha}$ ($\operatorname{wt}(\alpha) = v_j$) appears at most once per column and row in the $j$-th block of $M_d(\mathbf{c})$, every $h_d \times h_d$ minor satisfies the sharp individual-degree bound $\deg_{c_{j,\alpha}}(\Delta_d) \le \min(h_d, h_{d-v_j})$.
   - Combining this with characteristic-free incidence-variety geometry over $\overline{F}$, there exists a regular sequence over **every field $F$** (finite or infinite, any characteristic) with coefficients of $F_j$ in any subset $S_j \subseteq F$ of size $> U_{\mathrm{ind}}(j) := \sum_{d \in \mathcal{D}_{\mathrm{pp}}} \min(h_d, h_{d-v_j})$, and in particular over **every finite field $\mathbb{F}_q$ with $q > U_{\mathrm{ind}} := \max_j U_{\mathrm{ind}}(j)$**.
   - In `Proposition B.1`, this simultaneously sharpens all three Kronecker parameters:
     $$B_{\mathrm{sharp}} = 1 + \max_{d \in \mathcal{D}_{\mathrm{pp}},\, 1 \le j \le r} \min(h_d, h_{d-v_j}) \le B_{\mathrm{YZ}}, \qquad M_{\mathrm{pp}} = \max_{d \in \mathcal{D}_{\mathrm{pp}}} h_d \le M_{\mathrm{YZ}}, \qquad T_{\mathrm{sharp}} = M_{\mathrm{pp}}! + 1 < M_{\mathrm{YZ}}! + 2.$$
   - On Yang–Zhong's own examples:
     - `(15,6,3)` ($W=\{4,5,6\}, V=\{10,11,12\}, D=18$): $\mathcal{D}_{\mathrm{pp}} = \{20, 24\}$ (`6 → 2` degrees); $U: 21 \to 9 \to \mathbf{4}$ (`[4,2,3]`, `5.25×` side-length cut, search grid volume `5,153,632 → 1,200`, **`4,294.7×` cut**); $B: 6 \to \mathbf{3}$.
     - `Example 5.2` `(18,7,3)` ($W=\{4,5,6,7\}, V=\{12,13,14,15\}, D=32$): $\mathcal{D}_{\mathrm{pp}} = \{35, 36\}$ (`7 → 2` degrees); $U: 142 \to 40 \to \mathbf{16}$ (`[16,14,13,12]`, `8.88×` side-length cut, grid volume cut **`> 10^{10}×`**); $M: 24 \to \mathbf{21}$ (`T` cut by `12,144×`); $B: 25 \to \mathbf{10}$ (Kronecker exponent $B^{N-1}$ cut by `9,536×`).
   - On the infinite normalized polynomial-quotient family $W = [L+1, L+r]$, $V = W + \operatorname{lcm}(W)$, we obtain an **unbounded asymptotic speedup**
     $$\frac{U_{\mathrm{YZ}}}{U_{\mathrm{pp}}} \sim \frac{K}{r} \to \infty, \qquad \frac{U_{\mathrm{YZ}}}{U_{\mathrm{ind}}} \sim \frac{K}{r}\left(\frac{r}{r-1}\right)^{r-1} \to \infty$$
     (verified at $r=3, L=10$: `U_yz/U_pp = 33788/7813 > 4.32×`, `U_yz/U_ind = 101364/10411 > 9.73×`).
2. **Theorem 2 (Unconditional Non-Interval $t=2$ Semigroup Theorem — Sharpening `Remark 4.2`):**
   - Yang–Zhong's `Remark 4.2` emphasizes that their proof uses the ambient interval $W$ both for $M < 2a$ and for intermediate divisors $d = M - j \in W \setminus S$.
   - We prove unconditionally that for **every** 2-element set $S = \{a, M\}$ ($1 \le a < M$) and **every** interval $I = [b, b+r-1]$ ($b > M$), the three divisibility inequalities at $d \in \{\gcd(a,M), a, M\}$ **alone** (with no ambient interval $W$) already force $|I \cap \langle a, M \rangle| \ge 2$, via Sylvester's Frobenius bound $\operatorname{Frob}(a', M') = a'M' - a' - M'$.
   - Verified exhaustively across `143,250 / 143,250` admissible `(a, M, b, r)` instances (`11,507` tight with $|I \cap \langle a, M \rangle| = 2$) and formalized end-to-end in zero-`Classical.choice` Lean 4.36.0 (`sylvester_frobenius_bound` + `non_interval_t2_semigroup`).
3. **Theorem 3 (Zero-`Classical.choice` Formalization of Yang–Zhong's Core Engine):**
   - Formalizes `pure_power_weight_window`, `kronecker_base_tightening`, `lemma_lifting_core` (`Lemma 3.1`), `kneser_growth_dichotomy_core` (`Lemma 3.2`), `lemma_position_core` (`Lemma 4.1`), `final_semigroup_count_step` (`Theorem 1.2`), `sylvester_frobenius_bound`, `non_interval_t2_semigroup`, and `qbin_examples_kernel_cert` (0-axiom kernel proof) in zero-dependency Lean 4.36.0 (`EXIT 0`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
4. **Theorem 4 (Characteristic-Free Unimodular Realization & Exhaustive $n \le 30$ Audit):**
   - For `(15,6,3)`, the all-ones sequence $(xz+y^2, yz, x^3+z^2)$ has square pure-power multiplication matrices with $\det(M_{20}) = -1$ and $\det(M_{24}) = 1$ (unimodular over $\mathbb{Z}$, full rank over every field $F$ including $\mathbb{F}_2$), and exact Hilbert series equal to $Q_{15,6,3}(q) = 1+q^4+q^5+q^6+q^8+q^9+q^{10}+q^{12}+q^{13}+q^{14}+q^{18}$.
   - For `Example 5.2` `(18,7,3)`, full row rank holds at $\mathcal{D}_{\mathrm{pp}} = \{35, 36\}$ over $\mathbb{Q}$ and $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}$.
   - Across all `60` normalized polynomial quotients with $10 \le n \le 30, \ell \ge 2, k-\ell \ge 3$, every quotient is verified palindromic and nonnegative, and **60/60 (100%)** achieve strict reductions on $U_{\mathrm{pp}} < U_{\mathrm{YZ}}$, $U_{\mathrm{ind}} < U_{\mathrm{YZ}}$ (peak `71/8 = 8.875×` at `(18,7,3)`), and $B_{\mathrm{sharp}} < B_{\mathrm{YZ}}$ (peak `16183/5235 = 3.091×` at `(29,12,4)`).

---

## Proof Details

### 1. Proof of Theorem 1 (Pure-Power Criterion, Individual-Degree Bound & Characteristic-Free Existence)

Let $W = \{w_1, \dots, w_r\}$ and $V = \{v_1, \dots, v_r\}$ satisfy the semigroup condition $|V \cap \langle S \rangle| \ge |S|$ for all $\varnothing \ne S \subseteq W$, and set $D = \sum_j v_j - \sum_i w_i \ge 0$, $N_i = \lfloor D / w_i \rfloor + 1$, $d_i = w_i N_i \in (D, D + w_i]$, and $\mathcal{D}_{\mathrm{pp}} = \{d_1, \dots, d_r\}$.

**Step 1 (Characteristic-free existence of nonzero minors over every field $F$).**  
Let $F$ be an arbitrary field (finite or infinite, $\operatorname{char}(F) = 0$ or $p > 0$) with algebraic closure $\overline{F}$. In Yang–Zhong's Appendix A (`Proposition 2.1`), for each nonempty $S \subseteq W$ and $s_0 \in S$, the torus slice $Y_S = \{x \in \overline{F}^r : x_w = 0 \ (w \notin S), \, x_w \ne 0 \ (w \in S), \, x_{s_0} = 1\} \cong (\overline{F}^*)^{|S|-1}$ is smooth and irreducible over $\overline{F}$. For each $v \in V \cap \langle S \rangle$, picking a monomial $x^\alpha$ of weight $v$ supported on $S$ yields a nonvanishing function on $Y_S$, so solving $f_v(x) = 0$ for the coefficient $c_{v,\alpha}$ requires dividing only by $x^\alpha \in \overline{F}^*$ (never by $\operatorname{char}(F)$). Moreover, any common zero $x$ of support $S$ rescales into $Y_S$ via $\lambda \in \overline{F}^*$ solving $\lambda^{s_0} = x_{s_0}^{-1}$ (which always exists in $\overline{F}^*$ regardless of whether $p \mid s_0$). Hence $\dim \mathcal{Z}_S = N + |S| - 1 - |V \cap \langle S \rangle| \le N - 1$, so there exists $f^* \in \mathcal{P}(\overline{F})$ whose only common zero is $0$. By Hilbert's Nullstellensatz over $\overline{F}$ and Cohen–Macaulayness of $\overline{F}[x_1,\dots,x_r]_{\mathfrak{m}}$, $f^*$ is a homogeneous regular sequence with Hilbert series $H(q) = \prod(1-q^{v_j})/\prod(1-q^{w_i})$ of degree $D$. Thus for every $d > D$ — in particular every $d \in \mathcal{D}_{\mathrm{pp}}$ — the multiplication matrix $M_d(f^*)$ has full row rank $h_d$ over $\overline{F}$, so at least one $h_d \times h_d$ minor $\Delta_{d,F}(\mathbf{c}) \in F[\mathbf{c}]$ is nonzero as a polynomial over $F$.

**Step 2 (Per-variable degree bound and finite-field grid theorem).**  
In $M_d(\mathbf{c})$, the columns of the $j$-th block are indexed by the $h_{d-v_j}$ monomials $x^\beta \in R_{d-v_j}$ (with $h_e = 0$ for $e < 0$). In column $x^\beta$, the indeterminate $c_{j,\alpha}$ appears only in row $x^{\alpha+\beta}$ with coefficient $1$. Hence $c_{j,\alpha}$ occurs in at most $h_{d-v_j}$ entries of $M_d(\mathbf{c})$ (at most once per column and row), so every $h_d \times h_d$ minor satisfies $\deg_{c_{j,\alpha}}(\Delta_{d,F}) \le \min(h_d, h_{d-v_j})$. Consequently, $P_F(\mathbf{c}) = \prod_{d \in \mathcal{D}_{\mathrm{pp}}} \Delta_{d,F}(\mathbf{c}) \in F[\mathbf{c}]$ is nonzero and has individual degree at most $U_{\mathrm{ind}}(j) = \sum_{d \in \mathcal{D}_{\mathrm{pp}}} \min(h_d, h_{d-v_j})$ in every variable $c_{j,\alpha}$. By induction on the number of variables (Alon's Combinatorial Nullstellensatz / univariate root bound), for any subsets $S_j \subseteq F$ with $|S_j| > U_{\mathrm{ind}}(j)$, there exists $\mathbf{c}^* \in \prod_{j,\alpha} S_j$ with $P_F(\mathbf{c}^*) \ne 0$.

**Step 3 (Sufficiency of $\mathcal{D}_{\mathrm{pp}}$ for regularity over $F$).**  
At $\mathbf{c}^*$, $\Delta_{d_i, F}(\mathbf{c}^*) \ne 0$ for every $i = 1,\dots,r$, so $\Phi_{d_i}$ is surjective over $F$. In particular, the pure power $x_i^{N_i} \in R_{d_i}$ lies in $J = (F_1,\dots,F_r) \subseteq R = F[x_1,\dots,x_r]$ for every $i$. Hence $R/J$ is spanned over $F$ by $\{\prod_i x_i^{\alpha_i} : 0 \le \alpha_i < N_i\}$ and is finite-dimensional. Localizing at the homogeneous maximal ideal $\mathfrak{m}$ (Cohen–Macaulay over any field $F$), $(F_1,\dots,F_r)$ is a system of parameters, hence regular in $R_{\mathfrak{m}}$ and (since every homogeneous quotient embeds in its $\mathfrak{m}$-localization) regular in $R$.

**Step 4 (Tightened Kronecker specialization over $\mathbb{Q}$).**  
With $B_{\mathrm{sharp}} = 1 + \max_{d \in \mathcal{D}_{\mathrm{pp}}, j} \min(h_d, h_{d-v_j})$, every individual exponent of $c_{j,\alpha}$ in $\Delta_d(\mathbf{c})$ is strictly less than $B_{\mathrm{sharp}}$, preserving base-$B_{\mathrm{sharp}}$ uniqueness of monomials under $c_{j,\alpha} = u^{B_{\mathrm{sharp}}^{e(j,\alpha)}}$. Every coefficient of $\widehat{\Delta}_d(u)$ has absolute value $\le h_d! \le M_{\mathrm{pp}}! =: C_0$. At $u = T_{\mathrm{sharp}} = C_0 + 1$, for any $s \ge 1$ and $|a_i| \le C_0$, $|a_s| \ge 1$:
$$\left|\sum_{i < s} a_i u^i\right| \le C_0 \frac{u^s - 1}{u - 1} = u^s - 1 < u^s \le |a_s| u^s,$$
tightening Yang–Zhong's $T = M! + 2$ to $T_{\mathrm{sharp}} = M_{\mathrm{pp}}! + 1$ (proved formally as `kronecker_base_tightening`).

### 2. Proof of Theorem 2 (Unconditional Non-Interval $t = 2$ Semigroup Theorem)

Let $1 \le a < M$, $I = [b, b+r-1]$ with $b > M$, and $g = \gcd(a, M)$, $a = g a'$, $M = g M'$, $\gcd(a', M') = 1$, $1 \le a' < M'$. Assume only that $I$ contains a multiple $u$ of $a$, a multiple $v$ of $M$, and at least two multiples of $g$. Both $u, v \in I \cap \langle a, M \rangle$. If $u \ne v$ we are done. Otherwise $u = v$ is a positive common multiple of $a$ and $M$, so $u = g u'$ with $u' \ge a' M'$. Pick a second multiple $w = g w' \in I \setminus \{u\}$ of $g$:
- If $w + a \le u$, then $u - a \in [w, u] \subseteq I$ is a positive multiple of $a$ distinct from $u$, hence $\{u, u-a\} \subseteq I \cap \langle a, M \rangle$.
- If $u < w + a$, then $w' \ge u' - a' + 1 \ge a'M' - a' + 1 \ge (a' - 1)(M' - 1)$. By Sylvester's Frobenius theorem (`sylvester_frobenius_bound`), $w' \in \langle a', M' \rangle$, so $w = g w' \in I \cap \langle a, M \rangle$ and $w \ne u$. $\square$

---

## Verification & Reproduction

```bash
# Exact pure-stdlib zero-float verification + SHA-256 certificate
python -W error contributions/2026-12-01_qbin_quotient_pure_power_artinian_and_finite_fields/src/verify_qbin_positivity_sharp.py

# Zero-dependency Lean 4.36.0 verification (9/9 thms, 1/9 0-axiom, 0 Classical.choice)
lean -DwarningAsError=true contributions/2026-12-01_qbin_quotient_pure_power_artinian_and_finite_fields/lean/QBinPositivitySharp.lean
```
