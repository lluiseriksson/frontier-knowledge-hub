# Complete Resolution of Three-Gap Entropy Shortfall Blanks, Exact Discrepancy & Hurwitz–Markov Extremizers, and Sharpened Range/Variance Bounds

- **Target Paper:** J. N. Ridley, *"Alternatives to discrepancy in the Three-gap Theorem"*, [`arXiv:2612.00093`](https://arxiv.org/abs/2612.00093) (Dec 2026), Conclusion Table & all five dispersion measures.
- **Sweep / Contribution / Opportunity:** Sweep `#275` / Contribution `#254` / `OPP-2026-12-02-300`.
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier [`verify_three_gap_entropy_markov_sharp.py`](src/verify_three_gap_entropy_markov_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `81e5fd50a6d66d9952fd159cdbff9e20ff323007e89bb0a74b702af2ca295dd0`, including certified pure-`Fraction` rational interval brackets for $\sqrt{5}, \log\varphi, \log 5, \log\log\varphi, \log(10/7)$) and zero-dependency Lean 4.36.0 proof [`ThreeGapEntropyMarkovSharp.lean`](lean/ThreeGapEntropyMarkovSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/20` zero-axiom theorems).

---

## 1. Executive Summary — Every Row of Ridley's Conclusion Table Upgraded or Solved Exactly

In `arXiv:2612.00093`, Ridley summarizes asymptotic bounds for five dispersion measures of the Three-Gap Theorem (Discrepancy, Range, Variance, Entropy Shortfall, and Packing Efficiency / Imaginary Part), leaving **both** $\alpha \not\asymp \varphi$ cells of **Entropy Shortfall** blank as *"intractable"* (Section *Entropy shortfall*, p. 9), stating an unproved `<= 1.207107` table entry for Discrepancy $\liminf$, reversing the monotonicity signs of the Range formula on line 225, and leaving loose inequalities for Discrepancy $\limsup$ (`> 2`), Range (`3/7`, `20/17`), Variance (`9/196`, `1/9`), and Imaginary Part (`>= 5/4`).

We **fill BOTH "intractable" Entropy Shortfall blanks**, prove **THREE exact sharp constants** (all uniquely attained at the silver mean $\alpha \asymp \sqrt{2} - 1 = [0; \overline{2}]$), **strictly sharpen EVERY remaining inequality**, and **repair both technical slips**:

| Measure | Ridley $\sup_{\alpha \not\asymp \varphi}\liminf$ | **Our Proven Bound** | $\alpha \asymp \varphi$ (`[liminf, limsup]`) | Ridley $\inf_{\alpha \not\asymp \varphi}\limsup$ | **Our Proven Bound** |
|---|---|---|---|---|---|
| **Discrepancy** | $\le 1.207107$ *(unproved)* | **$=\frac{1+\sqrt{2}}{2} \approx 1.207107$ (EXACT)** | $[1.170820, 1.894427]$ | $> 2$ | **$=\frac{4+3\sqrt{2}}{4} \approx 2.060660$ (EXACT; gap $\ge \frac{126}{61}$)** |
| **Range** | $\le \frac{3}{7} \approx 0.428571$ | **$\le \frac{3}{8} = 0.375$** | $[0.447214, 1.170820]$ | $\ge \frac{20}{17} \approx 1.176471$ *(mono swapped)* | **$\ge \frac{72}{61} \approx 1.180328$ (repaired)** |
| **Variance** | $\le \frac{9}{196} \approx 0.045918$ | **$\le \frac{9}{280} \approx 0.032143$ ($-30\%$)** | $[0.047214, 0.109017]$ | $\ge \frac{1}{9} \approx 0.111111$ | **$\ge \frac{13}{98} \approx 0.132653$ ($+19.4\%$)** |
| **Entropy Shortfall** | **BLANK ("intractable")** | **$\le \frac{(\log(10/7))^2}{8} \approx 0.015902$** (rational $\le \frac{9}{392} \approx 0.022959$) | $[0.024701, 0.053554]$ | **BLANK ("intractable")** | **$\ge \frac{39}{686} \approx 0.056851$** |
| **Imaginary Part** | $= 1$ | $= 1$ | $[1, \frac{\sqrt{5}}{2} \approx 1.118034]$ | $\ge \frac{5}{4} = 1.25$ | **$=\sqrt{2} \approx 1.414214$ (EXACT; gap $\ge \frac{61}{42}$)** |

---

## 2. Key Proof Mechanisms

1. **Resolution of BOTH "Intractable" Entropy Shortfall Blanks (Zero Transcendental Equations!):**
   - **Lower Limit ($\sup_{\alpha \not\asymp \varphi}\liminf E$):** At the start of the last ripple ($i = q_{n+1} - 1, j = 0$), there are only two gap lengths and $H_{\mathrm{short}}(a, b) = \frac{b(1+a)\log(1+a)}{1+ab} - \log(1+ab)$ ($a = \alpha_{n+1}, b = \beta_{n+1}$). Its partial derivative collapses to
     $$\frac{\partial H_{\mathrm{short}}}{\partial a} = \frac{b(1 - b)\log(1 + a)}{(1 + ab)^2}.$$
     By our exact completing-the-square identity $(1+ab)^2 - 4(1+a)b(1-b) = (1 - (2+a)b)^2 \ge 0$, we obtain $\frac{\partial H_{\mathrm{short}}}{\partial a} \le \frac{\log(1+a)}{4(1+a)}$, which integrates in closed form to
     $$H_{\mathrm{short}}(a, b) \le \frac{(\log(1 + a))^2}{8} \le \frac{a^2}{8}.$$
     Since $\alpha_{n+1} < \frac{3}{7}$ infinitely often for every $\alpha \not\asymp \varphi$, we obtain $\liminf E \le \frac{(\log(10/7))^2}{8} \approx 0.015902$ (and purely rational $\le \frac{9}{392} \approx 0.022959 < \frac{247}{10000} < E_{\liminf}(\varphi) \approx 0.024701$).
   - **Upper Limit ($\inf_{\alpha \not\asymp \varphi}\limsup E$) via Universal Rational KL–Variance–Discrepancy Inequality:** For every $u > 0$, $h(u) := 2(u+2)(u\log u - u + 1) - 3(u-1)^2$ satisfies $h(1) = h'(1) = h''(1) = 0$ and $h'''(u) = \frac{4(u-1)}{u^2}$, so $\frac{u\log u - u + 1}{(u-1)^2} \ge \frac{3}{2(u+2)}$ for all $u > 0$. Summing over normalized gaps $X_r \in (0, D(p)]$ yields the universal sandwich
     $$H_{\mathrm{short}}(p) \ge \frac{3\,V(p)}{2(D(p) + 2)}.$$
     Evaluating at the **single explicit midpoint $(i = 0, x = \tfrac{1}{2})$** with $a = \frac{3}{7} - u \in [0, \frac{3}{7}]$ and $b \in [0, 1]$ yields exact integer polynomial certificates (Theorems 2–5 in Lean) proving simultaneously:
     $$V\bigl(a, b, 0, \tfrac{1}{2}\bigr) \ge \frac{13}{98} \approx 0.132653 > \frac{1}{9}, \qquad \frac{3\,V(a, b, 0, \tfrac{1}{2})}{2(D(a, b, 0, \tfrac{1}{2}) + 2)} \ge \frac{39}{686} \approx 0.056851 > \frac{54}{1000} > E_{\limsup}(\varphi) \approx 0.053554.$$

2. **Exact Sharp Constants for Discrepancy & Imaginary Part (All Uniquely Attained at $\sqrt{2} - 1$):**
   - **$\sup_{\alpha \not\asymp \varphi} \liminf D = \frac{1 + \sqrt{2}}{2}$:** From $\min\bigl(\frac{1+x}{1+xy}, \frac{1+y}{1+xy}\bigr) \le \frac{1+t}{1+t^2}$ ($t = \min(x,y)$) and the pure rational square identity $2(1 + t^2)^2 - (1 + 2t - t^2)^2 = (t^2 + 2t - 1)^2 \ge 0$.
   - **$\inf_{\alpha \not\asymp \varphi} \limsup D = \frac{4 + 3\sqrt{2}}{4}$:** Exhaustive four-case proof: $q \ge 4 \implies D(1, 1) \ge \frac{9}{4}$; eventually $q \le 3$ with $q = 3$ i.o. $\implies \beta_n > \frac{1}{4}, D(0, 1) \ge \frac{27}{13}$; Class 2.1 at $(q_n, q_{n+1}) = (1, 2) \implies \beta_n > \frac{4}{7}, \alpha_n < \frac{3}{7}, D(0, 1) \ge \frac{126}{61}$; Class 2.2 ($\alpha \asymp \sqrt{2}-1$) $\implies \frac{4+3\sqrt{2}}{4}$ (with exact integer separation $18 \cdot 61^2 = 66978 < 67600 = 260^2$).
   - **$\inf_{\alpha \not\asymp \varphi} \limsup \operatorname{Im}(z) = \sqrt{2}$:** Self-contained continued-fraction proof: Class 3 gives $p_n/2 > \frac{3}{2}$, Class 2.1 at $(1, 2)$ gives $p_n > 2 + \frac{1}{3} + \frac{4}{7} = \frac{61}{21} > 2\sqrt{2}$ ($8 \cdot 21^2 = 3528 < 3721 = 61^2$), Class 2.2 gives $\sqrt{2}$.

3. **Range Sharpening & Line-225 Monotonicity Repair:**
   - Exact difference identities (Theorem 16) prove $f(\alpha, \beta) = \frac{(2+\beta)(1-\alpha)}{1+\alpha\beta}$ is **strictly decreasing** in $\alpha$ and **strictly increasing** in $\beta$ (repairing Ridley's swapped prose on line 225). Combined with Class 2.1's $\beta_n > \frac{4}{7}, \alpha_n < \frac{3}{7}$ this upgrades $\frac{20}{17}$ to $\frac{72}{61} \approx 1.180328$, while keeping $(1+\alpha_{n+1}\beta_{n+1})^{-1}$ upgrades $\liminf R$ from $\frac{3}{7}$ to $\frac{3}{8} = 0.375$.

---

## 3. Lean 4.36.0 Formalization (`20 / 20` Theorems, `0 Classical.choice`)

All 20 theorems in [`ThreeGapEntropyMarkovSharp.lean`](lean/ThreeGapEntropyMarkovSharp.lean) compile with zero dependencies under `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/20` zero-axiom theorems).
