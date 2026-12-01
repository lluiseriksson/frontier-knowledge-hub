# Circuit Complexity of CLIQUE With a Logarithmic Negation Budget (`arXiv:2611.41792v1`): Exact Universal $\frac{2\sqrt{R}}{B}$ Ceiling of the Rao-Matching Pipeline, Constructive Quadratic Schedule (+3 Full Negation Gates), and Full Sub-Exponential $(k, s, t)$ Trade-Off

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Source paper:** Bruno Andrades, *Circuit complexity of $\operatorname{CLIQUE}$ with a logarithmic negation budget*, [`arXiv:2611.41792v1`](https://arxiv.org/abs/2611.41792v1)
- **Verification:**
  - Zero-float exact-$\mathbb{Q}/\mathbb{Z}$ Python verifier: [`src/verify_clique_negation_budget_sharp.py`](src/verify_clique_negation_budget_sharp.py) (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 8c1c5aaf8828b514`, `OVERALL: ALL PASS`, `0.16s`)
  - Zero-dependency Lean 4.36.0 kernel: [`lean/CliqueNegationBudgetSharp.lean`](lean/CliqueNegationBudgetSharp.lean) (`lean -DwarningAsError=true`, 4/4 theorems, `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2.25s`)

---

## Executive Summary

Andrades (`arXiv:2611.41792v1`) combines Amano–Maruoka's boundary-cover theorem (`[AM05]`), a telescoping chain $k \le L_0 < \dots < L_m \le n$, a complement-Turán/König reduction (`Lemma 4.1`), and Rao's monotone matching lower bound (`[R26]`, $2^{\Omega(d/\sqrt{r})}$) to prove that any polynomial-size circuit computing $\operatorname{CLIQUE}(n, \lfloor n/2 \rfloor)$ uses at least $\frac{1}{2}\log_2 n - \log_2\log_2 n - O(1)$ $\operatorname{NOT}$ gates.

This contribution audits Andrades's entire proof pipeline (confirming mathematical soundness), sharpens both the telescoping bound and the step schedule for a **+3 full negation-gate improvement**, proves an **exact zero-calculus ceiling** showing why the 1D Rao-matching pipeline cannot break $\frac{1}{2}\log_2 n$, and extends the bound to the full $(k, s, t)$ sub-exponential trade-off surface:

1. **Sharp $\varepsilon = 1/m^2$ Telescoping (+1 Full Negation Gate) & $9/4$ Hoeffding Midpoint Sharpening (Theorem 1):**
   Replacing $\varepsilon = 1/m$ by $\varepsilon = 1/m^2$ in `Claim 3.2` / `Lemma 2.1` keeps $\ell = O(m^4 L \log L)$ polynomial in `Lemma 3.1` while tightening the boundary-cover inequality from $2(2^{t+1} - 1) \ge m$ to $(m + 1)(2^{t+1} - 1) \ge m^2$, which forces **$2^{t+1} - 1 \ge m$** (i.e. $t \ge \lceil \log_2(m+1) \rceil - 1$, gaining **+1 full negation gate** over Andrades's `2/m` bound!). Choosing the midpoint threshold $\tau = \frac{a+b}{2}\ell$ in `Lemma 3.1` also improves Hoeffding's exponent from $2/9$ to $1/2$ (exact factor **$9/4 = 2.25\times$**).

2. **Exact Zero-Calculus Universal Ceiling $m \cdot B \le 2\sqrt{R}$ of the Rao-Matching Pipeline (Theorem 2):**
   Using the pure algebraic inequality $v^2 - u^2 \le 2v(v - u)$ ($\iff (v - u)^2 \ge 0$), we prove unconditionally that **every** monotone step schedule $0 \le r_0 < r_1 < \dots < r_m \le R$ satisfying Rao's threshold $(r_{i+1} - r_i)/\sqrt{r_{i+1}} \ge B$ obeys
   $$m \cdot B \;\le\; \sum_{i=0}^{m-1} \frac{r_{i+1} - r_i}{\sqrt{r_{i+1}}} \;\le\; 2(\sqrt{r_m} - \sqrt{r_0}) \;\le\; 2\sqrt{R} \implies m \;\le\; \frac{2\sqrt{R}}{B}.$$
   Verified against exact dynamic programming across 5 regimes (`R = 100..2500`), this establishes **$\frac{1}{2}\log_2 n - \log_2\log_2 n + O(1)$ as an intrinsic ceiling** of any 1D vertex-chain reduction feeding into Rao's $2^{\Omega(d/\sqrt{r})}$ bound — explaining structurally why the $(1-o(1))\log n$ and $(2-o(1))\log n$ improvements mentioned in the manuscript's AI declaration must replace either the $1/\sqrt{r}$ monotone exponent or the 1D vertex-size chain.

3. **Constructive Integer-Square Quadratic Schedule (+2 Full Negation Gates; +3 Combined) & Full $(k, s, t)$ Sub-Exponential Trade-Off (Theorem 3):**
   Andrades's uniform schedule $r_i = \frac{k}{2} + i d$ achieves only $m_{\mathrm{Andrades}} = \lfloor \sqrt{R}/(2B) \rfloor$ (one-fourth of the universal ceiling!). We construct the explicit integer-square schedule
   $$s_i = K(i + c), \qquad r_i = s_i^2, \qquad K = \left\lceil \frac{B(c + 1)}{2c + 1} \right\rceil,$$
   proving universally for all $i \ge 0$ that $(r_{i+1} - r_i)^2 \ge B^2 r_{i+1}$, attaining $(1 - \varepsilon)\frac{2\sqrt{R}}{B}$ steps — a **$4(1 - \varepsilon)\times$ gain (+2 full negation gates; +3 gates combined with Theorem 1)**, verified concretely across $R \in \{2^{16}, 2^{20}, 2^{24}, 2^{28}\}$ (`m: 8->18, 25->83, 85->305, 292->1082`; `t: 2->4, 3->6, 5->8, 7->10`).
   This generalizes Theorem 1.1 to **every** clique size $\lfloor n/2 \rfloor \le k \le n - 2$ ($R = \min(k-1, n-k+1)$) and **every** sub-exponential size $s = 2^B$:
   $$\log_2 \operatorname{Size}_t \operatorname{CLIQUE}(n, k) = \Omega\!\left(\frac{\sqrt{R}}{2^t}\right) - O(\log n),$$
   in particular showing that even circuits of stretched-exponential size $2^{n^\beta}$ ($0 < \beta < 1/2$) require $t \ge (\frac{1}{2} - \beta)\log_2 n - O(1)$ negations.

4. **Exact Complement-Turán / König Reduction Audit (`Lemma 4.1`, Theorem 4):**
   Formally proves in Lean 4 the balanced Turán part-count identities ($r$ parts of size $2$, $k - 1 - r$ singletons, $2r \le L$, complement $= r$-matching) and König embedding ($q = \min(r-1, d+1) < r$, $q - 1 \le d$) for all $k \le L \le 2(k-1)$.

---

## Scope & Honest Limitations

- All algebraic telescoping bounds, the universal $m B \le 2\sqrt{R}$ ceiling, the quadratic schedule verification, and the Lemma 4.1 Turán-complement parameter identities are proved unconditionally in Lean 4 (`0 Classical.choice`).
- As in `arXiv:2611.41792v1`, the monotone circuit lower bound $2^{\Omega(q/\sqrt{r})}$ (`[R26]`), Amano–Maruoka's boundary cover (`[AM05]`), and AKS monotone threshold circuits (`[AKS83, K89]`) are treated as cited external theorems.
