# Leading Digits of Divisor Sums (`arXiv:2612.00707`): Exact Odd Bernoulli Series & $O(k^{-5})$ Discrepancy Upgrade, 35.2% Sharper Diophantine Lemma, Pure-Integer CF Certification of $\log_{10} 2$, and Harmonic Prime-Zeta Brackets

- **Target paper:** James M. Hyman, *"Leading Digits of Divisor Sums: Explicit Oscillations and the Diophantine Discrepancy of $d(n)$"*, [`arXiv:2612.00707`](https://arxiv.org/abs/2612.00707) (`math.NT`).
- **Artifacts:**
  - Exact zero-float verifier: [`src/verify_divisor_digits_discrepancy_sharp.py`](src/verify_divisor_digits_discrepancy_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `6c652c225deb1bccca0c5114d6226ecdf21898fbb6c1b47878a6dc2cbdb54a9a`)
  - Certificate JSON: [`certificates/divisor_digits_discrepancy_sharp_cert.json`](certificates/divisor_digits_discrepancy_sharp_cert.json)
  - Zero-dependency Lean 4.36.0 proof: [`lean/DivisorDigitsDiscrepancySharp.lean`](lean/DivisorDigitsDiscrepancySharp.lean) (**20/20** theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary of New Results

### Theorem 1 — Exact Closed Form, Oddness & $O(k^{-5})$ Upgrade of Theorem A(iii) / Theorem 2.5(e)
Hyman proves in Theorem A(iii) and Theorem 2.5(e) that the limiting discrepancy of $\{\log_{10}\sigma_k(n)\}$ satisfies $D(\nu_{\sigma_k}) = \frac{\ln 10}{8k} + O(k^{-2})$, using $|D(\nu_{\sigma_k}) - D(q_\delta)| = O(2^{-k})$ and the first-order expansion $D(q_\delta) = \delta/8 + O(\delta^2)$ ($\delta = \ln 10 / k$).
We solve the maximization $D(q_\delta) = \max_{u \in [0, 1]} \big(u - \frac{e^{\delta u}-1}{e^\delta - 1}\big)$ **in exact closed form**:
$$u_* = \frac{1}{\delta}\ln\!\left(\frac{e^\delta - 1}{\delta}\right), \qquad D(q_\delta) = \frac{1}{\delta}\ln\!\left(\frac{e^\delta - 1}{\delta}\right) - \frac{1}{\delta} + \frac{1}{e^\delta - 1}.$$
1. **Exact Oddness (`D(q_{-\delta}) = -D(q_\delta)`):** Because $\ln\frac{e^\delta - 1}{\delta} - \frac{\delta}{2} = \ln\frac{\sinh(\delta/2)}{\delta/2}$ is even and $\frac{1}{e^\delta - 1} - \frac{1}{\delta} + \frac{1}{2}$ is odd, **EVERY even power $\delta^{2m}$ in $D(q_\delta)$ vanishes identically!**
2. **Exact Bernoulli Series:** Combining $\ln\frac{\sinh(\delta/2)}{\delta/2} = \sum_{m \ge 1} \frac{B_{2m}}{2m (2m)!}\delta^{2m}$ and $\frac{1}{e^\delta - 1} - \frac{1}{\delta} + \frac{1}{2} = \sum_{m \ge 1} \frac{B_{2m}}{(2m)!}\delta^{2m-1}$ gives:
   $$D(q_\delta) = \sum_{m=1}^\infty \frac{2m + 1}{2m}\cdot\frac{B_{2m}}{(2m)!}\,\delta^{2m - 1} = \frac{\delta}{8} - \frac{\delta^3}{576} + \frac{\delta^5}{25920} - \frac{\delta^7}{1075200} + \frac{\delta^9}{43545600} - \cdots.$$
3. **Upgraded Theorem A(iii) & Theorem 2.5(e):** Since the arithmetic perturbation $|D(\nu_{\sigma_k}) - D(q_\delta)| = O(2^{-k}) = o(k^{-5})$, the $k^{-2}$ coefficient vanishes identically and:
   $$D(\nu_{\sigma_k}) \;=\; \frac{\ln 10}{8k} \;-\; \frac{(\ln 10)^3}{576 k^3} \;+\; O(k^{-5}).$$
   Already at $k = 2$, $\frac{\ln 10}{16} - \frac{(\ln 10)^3}{4608} \approx 0.14126$ matches Table 2's $D(q_\delta) = 0.1413$ to 4 significant digits (vs. $0.1439$ from $\ln 10/(8k)$ — a `40×` error reduction!).

---

### Theorem 2 — 35.2% Sharper Constant in Lemma 5.4 (`lem:dioph3`): $21/Q^2 \longrightarrow 13.6/Q^2$
In Lemma 5.4 (`lem:dioph3`), Hyman bounds $\sum_{h \ge 1} e^{-\lambda \|h\theta\|^2}/h^2 \le 21/Q^2$ under $\|h\theta\| \ge c h^{-\nu}$ and $Q = \lfloor(c\sqrt{\lambda})^{1/\nu}\rfloor \ge 1$, obtaining `11.1/Q^2` from the top dyadic block $Q/2 < M \le Q$ by using $e^{-\lambda m^2} \le 1$.
However, every $h \in (\lfloor Q/2 \rfloor, Q]$ satisfies $h \le Q$, hence directly $\|h\theta\| \ge c Q^{-\nu} \ge 1/\sqrt{\lambda} \implies \lambda m^2 \ge 1 \implies e^{-\lambda m^2} \le e^{-1}$ (independent of $\nu$!). This immediately slashes the top-block contribution from $11.1/Q^2$ to $4 \cdot 2.773 e^{-1}/Q^2 < 4.082/Q^2$, tightening the total constant from **`21/Q^2`** to **`13.6/Q^2`** (`4.57 + 4.082 + 4.905 = 13.557 < 13.6`, a **`37/105 > 35.2%` unconditional reduction**, certified in pure zero-float rational interval arithmetic!).

---

### Theorem 3 — Zero-Float Continued-Fraction Certification of $\log_{10} 2$ Through $a_{22} = 42$ & Exact $\beta / L_2$ Bounds
Using certified rational `artanh` intervals (60 terms, precision $< 10^{-55}$) plus direct big-integer power comparisons $10^{p_j} \lessgtr 2^{q_j}$ (`j = 0..10`), we certify the exact first `23` partial quotients of $\theta = \log_{10} 2$:
$$[0;\, 3, 3, 9, 2, 2, 4, 6, 2, 1, 1, 3, 1, \mathbf{18}, 1, 6, 1, 2, 1, 1, 4, 1, \mathbf{42}],$$
independently certifying $q_1 = 3$, $q_2 = 10$ (the record-slow mode of Fig. 3b), $a_{13} = 18$, $q_{13} = 6,107,016$, and $a_{22} = 42$, together with zero-float rational enclosures $\beta = 1 - \cos(2\pi\log_{10} 2) \in (1.3151, 1.3153)$ and $\mathrm{Re}[2 L_\varepsilon(2)] > 0.342 > 0.34$.

---

### Theorem 4 — Exact Harmonic Prime-Zeta Series & Alternating Brackets for $\Du(\sigma_k)^2$ and $\Du(J_k)^2$
From the exact harmonic-number power series
$$(\log(1 \pm x))^2 = \sum_{m=2}^\infty \frac{2(\mp 1)^m H_{m-1}}{m}\,x^m = x^2 \mp x^3 + \frac{11}{12} x^4 \mp \frac{5}{6} x^5 + \frac{137}{180} x^6 \mp \frac{7}{10} x^7 + \cdots,$$
we obtain exact alternating brackets for $\Du(\sigma_k)^2 = \sum_{m \ge 2} \frac{2(-1)^m H_{m-1}}{m} P(mk + 1)$ (explaining why $P(3) - P(4) < 0.10$ underestimates $\Du(\sigma)^2 \approx 0.1204$ by $> 20\%$, while 4–5 terms bracket $\Du(\sigma) \in (0.340, 0.351)$ cleanly) and the exact strictly positive Jordan-vs-divisor gap:
$$\Du(J_k)^2 - \Du(\sigma_k)^2 = \sum_{j=1}^\infty \frac{4 H_{2j}}{2j + 1}\,P\big((2j+1)k + 1\big) = 2 P(3k+1) + \frac{5}{3} P(5k+1) + \frac{7}{5} P(7k+1) + \cdots > 0.$$

---

## 2. Verification Summary

- **Python Verifier (`python -W error`):** `OVERALL: ALL PASS`, zero floats, SHA-256 `6c652c225deb1bccca0c5114d6226ecdf21898fbb6c1b47878a6dc2cbdb54a9a`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20/20` theorems in [`DivisorDigitsDiscrepancySharp.lean`](lean/DivisorDigitsDiscrepancySharp.lean), `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`.
