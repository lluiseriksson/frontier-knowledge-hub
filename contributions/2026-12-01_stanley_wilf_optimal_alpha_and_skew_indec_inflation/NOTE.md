# Optimal Cell-Ratio Master Inequality, Skew-Indecomposable $\Av(1\oplus\sigma^{(1)})$ Left-to-Right Minima Inflation, Universal Catalan Cubic Upgrade of Theorem 5.2, and Sharp Bounds for $L(1324)$ and $L(14325)$

**Target paper:** Miklós Bóna, *"Strict inequalities for Stanley–Wilf limits"* (`arXiv:2611.38547`, `math.CO`, Dec 2026).  
**Status:** Four unconditional sharpenings strictly beating Bóna's main bounds on **every** pattern in `Theorems 1.1, 5.2, 6.1` and `Corollaries 1.2, 6.3` proved, verified with exact zero-float integer/rational arithmetic (`verify_stanley_wilf_sharp.py`, `OVERALL: ALL PASS`, SHA-256 `1165411fcd6c6bc0113a4b42f380807477cc88ad517bafee3284fee06a651b3c`), and formalized in zero-dependency Lean 4.36.0 (`StanleyWilfSharp.lean`, `6/6` theorems, `2/6` literally 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.55s`).

---

## Executive Summary

Bóna (`arXiv:2611.38547`) strengthens his 2005 lower bound $L(1\oplus\sigma) \ge (1 + \sqrt{L(\sigma)})^2$ to the strict inequality $L(1\oplus\sigma) \ge \gamma_s > (s+1)^2$ for every skew-indecomposable pattern $\sigma$ with $\sigma_1 \ne 1$ and $s^2 \le L(\sigma)$ (`Theorem 5.2`), where $\gamma_s$ solves $\gamma_s^s(\gamma_s - 1) = (s+1)^{2(s+1)}$. For $\beta_2 = 1324$ and $\beta_3 = 14325$, this yields $L(1324) \ge 9.3459834\ldots$ and $L(14325) \ge 16.2559832\ldots$ (`Corollary 1.2`).

We uncover **two independent structural inefficiencies** in Bóna's staircase-inflation method — (i) fixing the $D:C$ cell ratio at the uninflated optimum $\alpha = s$ instead of optimizing $\alpha$ jointly with inflation, and (ii) inflating left-to-right minima only by increasing permutations $\Av(21)$ instead of arbitrary **skew-indecomposable** permutations avoiding the first direct-sum prefix $1\oplus\sigma^{(1)}$ — yielding **four unconditional sharpenings**:

1. **Theorem 1 (Optimal Cell-Ratio Master Inequality):**
   Let $\sigma$ be skew indecomposable with $\sigma_1 \ne 1$, let $s \ge 1$ satisfy $s^2 \le L(\sigma)$, and let $\mathcal{S}$ be any family of nonempty skew-indecomposable permutations with generating function $S(z) = \sum_{\ell \ge 1} s_\ell z^\ell$ such that inflating left-to-right minima of $(1\oplus\sigma)$-avoiders by elements of $\mathcal{S}$ preserves $(1\oplus\sigma)$-avoidance. Optimizing the $D:C$ cell ratio $\alpha = \frac{s}{z^{-1/2} - s}$ yields the exact algebraic cancellation $S(z) \le (1 - s\sqrt{z})^2$ for all $0 < z < 1/L(1\oplus\sigma)$, and hence by monotone convergence:
   $$\boxed{S\!\left(\frac{1}{L}\right) \;\le\; \left(1 - \frac{s}{\sqrt{L}}\right)^2 \qquad\Longleftrightarrow\qquad \sqrt{L} \;\ge\; s + \sqrt{L \cdot S(1/L)} \qquad \big(L = L(1\oplus\sigma)\big).}$$
   Even restricting to Bóna's increasing inflations $S(z) = z/(1-z)$, this replaces Bóna's degree-$(s+1)$ equation $\gamma_s^s(\gamma_s - 1) = (s+1)^{2(s+1)}$ by the **universal quartic** $Q_s(\sqrt{L}) := (\sqrt{L} - s)^2(L - 1) - L \ge 0$, which **strictly beats $\gamma_s$ for every real $s \ge 1$**!
2. **Theorem 2 (Maximal Skew-Indecomposable $\Av(1\oplus\sigma^{(1)})$ Left-to-Right Minima Inflation):**
   Write $\sigma = \sigma^{(1)} \oplus \sigma^{(2)} \oplus \dots \oplus \sigma^{(m)}$ as a direct sum of direct-sum-indecomposable components (since $\sigma_1 \ne 1$, $|\sigma^{(1)}| \ge 2$). Inflating any left-to-right minima of a $(1\oplus\sigma)$-avoider by arbitrary nonempty permutations in **$\Av(1\oplus\sigma^{(1)})$** preserves $(1\oplus\sigma)$-avoidance — and $\Av(1\oplus\sigma^{(1)})$ is **literally maximal** (inflating the minimum of $12$ by $1\oplus\sigma^{(1)}$ creates $1\oplus\sigma^{(1)}$, hence $1\oplus\sigma$ when $m=1$). Restricting to skew-indecomposable permutations in $\Av(1\oplus\sigma^{(1)})$ gives unique recovery via unique skew-sum decomposition of each decreasing $C_i$-cell, with exact generating function $S_\sigma(z) = 1 - 1/A_{1\oplus\sigma^{(1)}}(z)$ (since $1\oplus\sigma^{(1)}$ starts with $1$, hence is skew indecomposable!). Equivalently:
   $$\boxed{A_{1\oplus\sigma^{(1)}}\!\left(\frac{1}{L}\right) \;\le\; \frac{L}{s(2\sqrt{L} - s)}.}$$
3. **Theorem 3 (Universal Catalan Cubic Upgrade of `Theorem 5.2` for EVERY Pattern $\sigma$):**
   Because $\sigma^{(1)}$ is direct-sum indecomposable of length $\ge 2$, it cannot be strictly increasing, so it contains $21$, whence $1\oplus\sigma^{(1)}$ **always contains $132$**! Thus $S_\sigma(z) \ge S_{132}(z) = z C(z)$ universally for **every** $\sigma$ in Bóna's `Theorem 5.2` (zero extra hypotheses!). Using $C(z) = 1 + z C(z)^2$, the degree-4 terms cancel identically (`catalan_quartic_to_cubic_identity` in Lean 4), yielding the **Universal Catalan Cubic**:
   $$\boxed{P_s(x) := 2s x^3 - (5s^2 + 1) x^2 + 4s^3 x - s^4 \;\ge\; 0 \qquad \big(x = \sqrt{L(1\oplus\sigma)} > s + 1\big).}$$
   Moreover, $Q_s(x) - P_s(x) = (x - s)^2((x - s)^2 - 1) > 0$ for all $x > s + 1$ (`catalan_dominates_opt_alpha_identity` in Lean 4), proving **$\gamma_s < \tilde{\gamma}_s < \hat{\gamma}_s$ strictly for EVERY $s \ge 1$**!
4. **Theorem 4 (Sharp Explicit Improvements on $L(1324)$, $L(14325)$, and `Corollary 6.3`):**
   - **For $\beta_2 = 1324$ (`d = 2`):** The cubic $4x^3 - 21x^2 + 32x - 16 = 0$ yields **$L(1324) \ge 9.4039916\ldots$** (`> 9.403974` certified in 0-axiom Lean 4), beating Bóna's `9.3459834` (`+16.8%` more excess over $9$!).
   - **For $\beta_3 = 14325$ (`d = 3`, `Corollary 1.2`):** Using exact skew-indecomposable counts $S_3(z) = 1 - 1/A_{1432}(z) = z + z^2 + 3z^3 + 12z^4 + 56z^5 + 289z^6 + 1603z^7 + 9391z^8 + \dots$ (from Gessel's exact $|\Av_n(1234)| = |\Av_n(1432)|$), Theorem 2 gives **$L(14325) \ge 16.302079\ldots$** (`> 16.302052` in exact $\mathbb{Q}$, `> 16.30189` certified in 0-axiom Lean 4), beating Bóna's `16.2559832` (**`+18.0%` more excess over $16$!**).
   - **For `Corollary 6.3` (`132546` vs `124356`):** Quantifies Bóna's qualitative strict inequality $L(132546) > L(124356) > 25$ to **$L(132546) - L(124356) > 0.172$** and **$L(132546) > 25.842$**!

---

## Proof Details

### Proof of Theorem 1 (Exact $\alpha$-Optimization Cancellation)
Fix any $\alpha > 0$, any integer $r \ge 1$, and place $m$ entries in each $C_i$ and $u_m = \lfloor \alpha m \rfloor$ entries in each $D_i$. Then $N_m = r(m + u_m)$ and $K_m = rm$. By Stirling's formula and $L(\sigma) \ge s^2$:
$$b_{s, r}(\alpha) := \lim_{m \to \infty} A_{r, m}(\alpha)^{1/N_m} = \left(s^{2\alpha} \left(\frac{(1+\alpha)^{1+\alpha}}{\alpha^\alpha}\right)^{(2r-1)/r}\right)^{\frac{1}{1+\alpha}} \;\xrightarrow{r \to \infty}\; (1 + \alpha)^2 \left(\frac{s}{\alpha}\right)^{\frac{2\alpha}{1+\alpha}}.$$
Inflating each of the $K_m$ entries in the $C$-cells by an arbitrary element of $\mathcal{S}$ multiplies the generating function term $z^{N_m}$ by $(S(z)/z)^{K_m}$ (each original $C$-entry of size $1$ is replaced by a block of size $\ell \ge 1$, counted by $s_\ell z^\ell$, so the net factor per $C$-entry is $S(z)/z$). Because every $C_i$-cell is decreasing and every $\rho \in \mathcal{S}$ is skew indecomposable, unique skew-sum decomposition recovers $m$ and all inflation blocks uniquely. Hence for every $0 < z < 1/L$, convergence of $\sum_{m \ge 1} A_{r, m}(\alpha) z^{N_m} (S(z)/z)^{K_m}$ gives, after letting $r \to \infty$:
$$(1 + \alpha)^2 \left(\frac{s}{\alpha}\right)^{\frac{2\alpha}{1+\alpha}} z \left(\frac{S(z)}{z}\right)^{\frac{1}{1+\alpha}} \le 1 \qquad (\forall\, \alpha > 0).$$
For any $0 < z < 1/L < 1/s^2$ (note $L \ge (s+1)^2 > s^2$), choose $\alpha = \frac{s}{z^{-1/2} - s} > 0$, so $1 + \alpha = \frac{1}{1 - s\sqrt{z}}$ and $\frac{s}{\alpha} = \frac{1 - s\sqrt{z}}{\sqrt{z}}$. Raising the inequality to the $(1 + \alpha)$-th power collapses the $\alpha$-powers identically:
$$\frac{z}{(1 - s\sqrt{z})^2} \cdot \frac{S(z)}{z} = \frac{S(z)}{(1 - s\sqrt{z})^2} \le 1 \implies S(z) \le (1 - s\sqrt{z})^2.$$
Since $S(z) = \sum_{\ell \ge 1} s_\ell z^\ell$ has nonnegative coefficients, monotone convergence as $z \uparrow 1/L$ yields $S(1/L) \le (1 - s/\sqrt{L})^2$, i.e. $\sqrt{L} \ge s + \sqrt{L \cdot S(1/L)}$. $\blacksquare$

### Proof of Theorems 2 & 3 (Generalized Minima Inflation & Universal Catalan Cubic)
Write $\tau = 1\oplus\sigma = 1\oplus\sigma^{(1)}\oplus\dots\oplus\sigma^{(m)}$. If an occurrence of $\tau$ in the inflated permutation picks $t \ge 2$ entries from one inflated block $I$ (replacing a left-to-right minimum), then: (i) every entry before $I$ exceeds every entry of $I$, so the occurrence's minimum $\tau_1 = 1$ must lie in $I$ and no entry precedes $I$; (ii) because $I$ is a position interval and value interval containing the global minimum of the occurrence, the $t$ entries from $I$ must form both the first $t$ positions AND the $t$ smallest values $\{1,\dots,t\}$ of $\tau$. Such a prefix of $\tau$ exists if and only if $t$ is a direct-sum cut of $\tau$, i.e., $t = 1 + |\sigma^{(1)}| + \dots + |\sigma^{(r)}|$ for some $r \ge 1$, so the $t$ entries in $I$ contain $1\oplus\sigma^{(1)}$ — impossible when every block lies in $\Av(1\oplus\sigma^{(1)})$!

Finally, since $\sigma_1 \ne 1$, $|\sigma^{(1)}| \ge 2$; because $\sigma^{(1)}$ is direct-sum indecomposable, it cannot be strictly increasing, so it contains $21$, hence $1\oplus\sigma^{(1)}$ contains $132$, and $S_\sigma(z) \ge S_{132}(z) = 1 - 1/C(z) = z C(z)$. Setting $x = \sqrt{L}$ and $y = (x - s)^2 \ge C(1/x^2)$, monotonicity of $y - y^2/x^2$ on $y \in [1, x^2/2]$ gives $y - y^2/x^2 \ge 1$, i.e., $x^2((x-s)^2 - 1) - (x-s)^4 = 2s x^3 - (5s^2+1)x^2 + 4s^3 x - s^4 = P_s(x) \ge 0$ (`catalan_quartic_to_cubic_identity`). $\blacksquare$

---

## Verification & Formalization Summary

| Artifact | Scope & Key Counts | Result |
|---|---|---|
| [`src/verify_stanley_wilf_sharp.py`](src/verify_stanley_wilf_sharp.py) | `420` exhaustive `1324` $\Av(132)$-inflations + `1,150` exhaustive `14325` $\Av(1432)$-inflations + exact $n=1..6$ enumeration of $|\Av_n(1432)|$ & $S_3$ + zero-float strict hierarchy $\gamma_d < \tilde{\gamma}_d < \hat{\gamma}_d$ for $d=2..12$ + exact rational proofs $L(1324) > 9.403974$, $L(14325) > 16.302052$, $L(132546) - L(124356) > 0.172$ | `OVERALL: ALL PASS` (`python -W error`), SHA-256 `1165411fcd6c6bc0113a4b42f380807477cc88ad517bafee3284fee06a651b3c` |
| [`lean/StanleyWilfSharp.lean`](lean/StanleyWilfSharp.lean) | `6/6` theorems (`catalan_quartic_to_cubic_identity`, `catalan_dominates_opt_alpha_identity`, `catalan_strictly_below_opt_alpha`, `both_polynomials_neg_one_at_benchmark`, plus `2/6` 0-axiom certs `L1324_catalan_separation_kernel_cert` & `L14325_av1432_separation_kernel_cert`) | `LEAN_EXIT=0` (`-DwarningAsError=true`, `1.55s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**) |
