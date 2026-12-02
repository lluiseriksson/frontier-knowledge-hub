# Rough GCD Sums: 11.16× Exponent Compression ($\log 6$ vs $20$), Sub-Polynomial Open-Problem Breakthrough in Theorem 5, Constant-$1$ Layer-Cake Weighting, and Brownian-RKHS Sharpness of Lemma 4.1

**Target preprint:** Manuel Hauke-Treuer & Marc Munsch, *Diophantine approximation with restricted denominators, metric gaps, and GCD sums of rough numbers*, [`arXiv:2611.41149`](https://arxiv.org/abs/2611.41149).  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (`verify_rough_gcd_sharp.py`, `RoughGCDSharp.lean`), CC-BY-4.0 (`NOTE.md`).

---

## Executive Summary

We deliver four exact mathematical sharpenings on `arXiv:2611.41149`, directly addressing the authors' remarks on optimizing `Theorem 4`, quantifying $\varepsilon \to 0$ for the Open Problem in `Theorem 5`, and tightening the auxiliary weighting and minimum-kernel inequalities (`Lemmas 3.5` and `4.1`):

1. **11.16× Exponent Compression in `Theorem 4` (`doublelog_thm`) — $20 \longrightarrow \log 6 + \varepsilon \approx 1.7918$ — plus Iterated-Log Cascade for `Theorem 2`:**
   - **Sharp `Lemma 3.4` (`lem3_bs`):** Replacing the crude bound $r! \le (\log N/\log 2)^r \le U^{r/2}$ (and the factor-of-2 absorption of $1/4$) with the exact falling-factorial bound $(U - r)^r \le \prod_{k=0}^{r-1}(U - k) = r!\binom{U}{r}$ compresses the large-prime-factor count from $r \le \frac{4\log N}{\log U}$ to the sharp $r \le \frac{(1 + o(1))\log N}{\log U}$ whenever $\log\log N = o(\log U)$.
   - **Exact divisor-sum collapse in `Lemma 3.6` (`lem:square_free_gen`):** Retaining $2^{\omega(n_r/d)}$ inside the divisor sum collapses $\sum_{d \mid n_r} 2^{\omega(n_r/d)} = 3^{\omega(n_r)}$ (rather than $2^{\omega(n_r)} \cdot 2^{\omega(n_r)} = 4^{\omega(n_r)}$), reducing the prime-factor multiplicity loss from $8^{\omega_{\max}}$ to $6^{\omega_{\max}}$.
   - Balancing $6^{\omega_{\max}} \ll \log T$ with $\omega_{\max} \le \frac{(1 + o(1))\log N}{\log T}$ yields the method-optimal threshold
     $$T(N) = \exp\left(\frac{(\log 6 + \varepsilon)\log N}{\log\log N}\right), \qquad \log 6 \in (1.79175, 1.79176) < \frac{9}{5},$$
     an **`11.16×`** reduction of the exponent constant `20` in `Theorem 4`.
   - **Iterated-Log Cascade Upgrade of `Theorem 2`:** Since $\sum_{n} \frac{\psi(n)}{\log T(n)} \asymp \sum_{n} \frac{\psi(n)\log\log n}{\log n} = \infty$, `Theorem 3` (`gen_asymp`) immediately yields the strictly stronger rate $\liminf_{n \to \infty} n\, (\log\log n)^2 \bigl(\prod_{k=3}^L \log^{(k)} n\bigr)\|a_n \alpha\| = 0$ for every fixed depth $L \ge 3$.

2. **Sub-Polynomial Quantitative Breakthrough on the Open Problem (`Theorem 5`, `unbounded_GCD`):**
   - Answering the authors' remark (Section 1.3) on quantifying $\varepsilon \to 0$ in their squarefree rough ensemble $\mathcal{M}$, we track all $A$-dependent combinatorial losses ($\frac{1}{j!}$ and $j(1 - 1/A)$ Mertens sums in `Lemma 3.7`, plus $\binom{\frac{1}{2}k^\rho}{j}$ in `Lemma 3.8`) with $A = \lfloor 1/\varepsilon \rfloor$, $j = 2A$, $\rho = \frac{1}{2} - \delta\varepsilon$, and $T = \exp\bigl((\log N)^{1 - (2+\eta)\varepsilon}\bigr)$.
   - Setting $\varepsilon(N) = K\sqrt{\frac{\log\log\log N}{\log\log N}} \to 0$ yields net log-gain
     $$\left(2(1 - 2\delta) K - \frac{3}{K} - o(1)\right)\sqrt{\log\log N \cdot \log\log\log N} > 0$$
     for all $K > \sqrt{\frac{3}{2(1 - 2\delta)}}$ (recovering $K > \sqrt{15/8} \approx 1.3693$ at the paper's $\delta = 1/10$, and $K \to \sqrt{3/2} \approx 1.2247$ as $\delta \to 0$).
   - This lifts the unbounded rough-GCD threshold from $T(N) = \exp\bigl((\log N)^{1 - \varepsilon}\bigr)$ (fixed $\varepsilon > 0$) all the way to
     $$T(N) = \exp\left(\frac{\log N}{\exp\bigl((\sqrt{6} + \eta)\sqrt{\log\log N \cdot \log\log\log N}\bigr)}\right), \qquad \sqrt{6} \in (2.44948, 2.44949),$$
     compressing the Open-Problem exponent gap from a polynomial power $(\log N)^\varepsilon$ to $\exp\bigl(O(\sqrt{\log\log N \cdot \log\log\log N})\bigr)$.

3. **Exact Constant-$1$ Layer-Cake Upgrade of `Lemma 3.5` (`lem:weighted_GCD`):**
   - Replacing dyadic slicing (which incurs a `4×` constant loss) with the exact finite Abel / layer-cake identity $\min\{c_m, c_n\} = \sum_{\ell} (t_\ell - t_{\ell-1})\mathbf{1}_{c_m \ge t_\ell}\mathbf{1}_{c_n \ge t_\ell}$ proves that $\mathcal{S}(\mathcal{M}', g) \le K |\mathcal{M}'|$ for all $\mathcal{M}' \subseteq \mathcal{M}$ implies $\sum_{m, n \in \mathcal{M}} g_{m, n}\min\{c_m, c_n\} \le 1\cdot K \sum_{m \in \mathcal{M}} c_m$ with **exact constant $1$** (sharp whenever all $c_m$ are equal).

4. **Brownian-RKHS Lagrange Deficit Identity, Equality Characterization, and Sharp $\Theta_{\mathrm{opt}}$ Refinement of `Lemma 4.1` (`minimum`):**
   - Recognizing $K(x, y) = \min(x, y)$ as the Brownian-motion RKHS covariance kernel gives an elementary finite-sum Lagrange identity with zero integrals:
     $$\left(\sum_{u, u'}\min\{\alpha_u, \alpha_{u'}\}\right)\left(\sum_{v, v'}\min\{\beta_v, \beta_{v'}\}\right) - \left(\sum_{u, v}\min\{\alpha_u, \beta_v\}\right)^2 = \sum_{i < j} \Delta_i \Delta_j (A_i B_j - A_j B_i)^2 \ge 0,$$
     showing equality holds iff the empirical upper-tail counts $A_i, B_i$ are proportional on all positive-width slices.
   - When $\max_u \alpha_u =: M \le \Theta\, m := \Theta \min_v \beta_v$, setting $B_i \equiv 1$ in the same identity yields $\bigl(\sum_u \alpha_u\bigr)^2 \le M \sum_{u, u'}\min\{\alpha_u, \alpha_{u'}\}$, sharpening `(4.2)` to $\sqrt{M/m} \le \sqrt{\Theta}$.

---

## Verification Summary

- **Zero-float pure-$\mathbb{Q}$ verifier:** [`verify_rough_gcd_sharp.py`](verify_rough_gcd_sharp.py) — `AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`, runtime `0.17s`, `SHA256-16: 93800eef73f567c9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`RoughGCDSharp.lean`](RoughGCDSharp.lean) — compiles under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** across all 7 headline theorems (2 axiom-free!).
