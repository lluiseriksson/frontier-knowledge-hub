# Quantitative Strong-BMV Commutator Stability, Exact Phase-Transition Monotonicity, Single-Even-$m$ $\mathcal{H}_-$ Collapse, and Indefinite $\Theta(\frac{\ln m}{m})$ Separation

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (note) / MIT (verifier & Lean 4.36.0 kernel)
- **Target Paper:** *Strong Bessis–Moussa–Villani property, commutation of operators, and applications*, `arXiv:2611.37945v1` (27 Nov 2026), specifically quantifying Theorems `Tcommute2`, `Thilbert`, `Tfinite`, and `Tnxn`.
- **Companion Verification:**
  - Pure-stdlib exact-$\mathbb{Q}$ verifier (`python -W error`, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: dcac8cc9c421943c`, `OVERALL: ALL PASS`): [`src/verify_strong_bmv_stability.py`](src/verify_strong_bmv_stability.py)
  - Zero-dependency Lean 4.36.0 kernel (`-DwarningAsError=true`, **9/9 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/StrongBMVStability.lean`](lean/StrongBMVStability.lean)

---

## Executive Summary

In `arXiv:2611.37945v1`, the authors establish qualitative asymptotic characterizations of commutativity via Hurwitz products $S_{m,l}(A, B) = \frac{1}{l!}\frac{d^l}{dt^l}(A + tB)^m|_{t=0}$:
- For PSD $A, B \succeq 0$, $S_{m,1}(A, B) \succeq 0$ for infinitely many $m \ge 1 \iff AB = BA$ (Theorem `Tcommute2`), whereas finitely many $m$ do not force $AB = BA$ (Theorem `Tfinite`).
- For general self-adjoint $A = A^*$, $S_{m,1}(A, B) \succeq 0$ for infinitely many $m \ge 1 \implies A^2 B = B A^2$ (Theorem `Thilbert`), and for infinitely many even $m$ ($m - 1$ odd) with $B \succeq 0 \implies AB = BA$ and $B|_{\mathcal{H}_-} = 0$ (Theorem `Tnxn`).

We upgrade all four qualitative statements into **sharp, spectrum-independent, dimension-free quantitative stability theorems**:

1. **Theorem 1 (Single-$m$ Quantitative Strong-BMV Commutator Inequality — Exact $O(1/m)$ Rate & Exact $m = 2$ Golden-Ratio Ceiling):**
   For **every** dimension $n \ge 1$ (and every positive bounded/trace-class pair $A, B \succeq 0$ on any Hilbert space), if **$S_{m, 1}(A, B) \succeq 0$ for a SINGLE integer $m \ge 2$**, then
   $$\|[A, B]\|_F^2 \;\le\; \frac{6}{m^2 - 1}\, \|A\|_{\mathrm{op}}^2\, \Big((\operatorname{Tr} B)^2 - \operatorname{Tr}(B^2)\Big),$$
   independent of the dimension $n$ and the spectral gaps of $A$!
   - Proved in three elementary algebraic lines with zero calculus: setting $t = \sqrt{\lambda_j/\lambda_i} \in (0, 1]$ and $z = t + t^{-1} - 2 = \frac{(1-t)^2}{t}$, the symmetric-pair sum satisfies
     $$S_m(t^2) = t^{-(m-1)}\sum_{j=0}^{m-1} t^{2j} \ge m + \left(\sum_{j=0}^{\lfloor m/2 \rfloor - 1}(m - 1 - 2j)^2\right) z = m + \frac{m(m^2 - 1)}{6}\, z,$$
     while $(1 - t^2)^2 = t(1+t)^2 z \le 4 z$ and AM–GM gives $S_m^2 \ge \frac{2}{3}m^2(m^2 - 1) z$, whence $h_m(\rho) = \frac{m^2(1-\rho)^2}{S_m^2} \le \frac{6}{m^2 - 1}$.
   - **Exact $m = 2$ Sharp Ceiling:** Via the exact $\mathbb{Z}[\sqrt{5}]$ factorization
     $$(10\sqrt{5} - 22)(1 + \rho)^2 - 4\rho(1 - \rho)^2 = \big(\rho - (\sqrt{5} - 2)\big)^2 (2\sqrt{5} + 2 - 4\rho) \ge 0 \qquad (\forall\,\rho \in [0, 1]),$$
     the sharp $m = 2$ constant is $10\sqrt{5} - 22 \approx 0.3606798$ (attained uniquely at $\rho = \sqrt{5} - 2 = \varphi^{-3}$), and the asymptotic universal constant is $c_* = \lim_{m\to\infty} m^2 \sup_{\rho} h_m(\rho) = \sup_{u > 0}\frac{4u^4}{\sinh^2 u} \approx 4.881032$ (within $1.23\times$ of our closed-form bound $6$). Matching $2 \times 2$ witnesses prove the $1/m$ decay rate is **exact and unimprovable**.

2. **Theorem 2 (Sharp Dichotomy for Indefinite $A = A^*$: Single-Even-$m$ Collapse of $\mathcal{H}_-$ vs. Single-Odd-$m$ $\Theta(\frac{\ln m}{m})$ Logarithmic Penalty):**
   - **(a) Single-Even-$m$ Collapse:** If $A = A^*$ is arbitrary self-adjoint, $B \succeq 0$, and $S_{2k, 1}(A, B) \succeq 0$ for a **single even $m = 2k \ge 2$**, then for every negative-eigenvalue eigenvector $v \in \mathcal{H}_-$ ($Av = \lambda v, \lambda < 0$), $0 \le \langle v, S_{2k,1}(A,B) v\rangle = 2k\lambda^{2k-1}\langle v, Bv\rangle \le 0$ **immediately forces $B|_{\mathcal{H}_-} = 0$** (sharpening Theorem `Tnxn` from infinitely many even $m$ to a single even $m$!) and yields the exact PSD stability bound $\|[A, B]\|_F^2 \le \frac{6}{m^2 - 1}\|A_+\|_{\mathrm{op}}^2((\operatorname{Tr} B)^2 - \operatorname{Tr}(B^2))$.
   - **(b) Single-Odd-$m$ Logarithmic Separation:** By contrast, for a single odd $m = 2k + 1 \ge 3$ and indefinite $A = \operatorname{diag}(1, -r)$ ($r \in (0, 1)$) with rank-1 $B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, $S_{m,1}(A,B) \succ 0 \iff m r^{(m-1)/2}(1 + r) > 1 + r^m$. Choosing $r = 1 - \frac{2\ln(2m)}{m}$ yields $S_{m,1}(A,B) \succ 0$ strictly while $\|[A^2, B]\|_F = \sqrt{2}(1 - r^2) = \Theta(\frac{\ln m}{m})$ — strictly larger than the PSD $O(1/m)$ rate by an unbounded $\Theta(\ln m)$ factor (explicit rational witnesses at $m = 5, 11, 21, 51, 101$ beat the PSD $6/(m^2-1)$ scale by $5\times, 10\times, 19\times, 31\times, 32\times$)!

3. **Theorem 3 (Exact Positive-Coefficient Monotonicity Factorization & Constructive Single-Step Sharpness of Theorem `Tfinite`):**
   For every $m \ge 1$ and $t = \sqrt{\rho} \in (0, 1)$, we prove the exact positive-integer polynomial factorization
   $$m\sum_{j=0}^{m} t^{2j} - (m + 1)\sum_{j=0}^{m-1} t^{2j+1} = (1 - t)^2 \sum_{k=0}^{2m-2} c_{m, k}\, t^k, \qquad c_{m, 2r} = (r+1)(m-r) > 0,\;\; c_{m, 2r+1} = (r+1)(m-1-r) \ge 0.$$
   Hence the $2 \times 2$ strong-BMV phase boundary $\eta_m(\rho) = \frac{m^2\rho^{m-1}(1-\rho)^2}{(1-\rho^m)^2}$ is **strictly decreasing** in $m \ge 1$ for every $\rho \in (0, 1)$: picking any $\eta \in (\eta_{M+1}(\rho), \eta_M(\rho))$ gives an explicit $2 \times 2$ pair $(A, B)$ with $S_{m, 1}(A, B) \succ 0$ for all $1 \le m \le M$ and $\det S_{m, 1}(A, B) < 0$ for all $m \ge M + 1$!

4. **Theorem 4 (Higher-Order $l = 2$ Exact $2 \times 2$ Word Formula & Rank-1 Negativity):**
   For $A = \operatorname{diag}(1, \rho)$ and $B = \begin{pmatrix} 1 & b \\ b & 1 \end{pmatrix}$ ($\eta = b^2$), we derive the exact closed form $(S_{m,2})_{11} = \binom{m}{2} + \eta P_m(\rho)$, $(S_{m,2})_{22} = \binom{m}{2}\rho^{m-2} + \eta Q_m(\rho)$, $(S_{m,2})_{12} = b(P_m(\rho) + Q_m(\rho))$ with $P_m(\rho) = \sum_{j=0}^{m-2}(m-1-j)\rho^j$ and $Q_m(\rho) = \rho^{m-2} P_m(\rho^{-1})$, proving $\det S_{m, 2}(A, B) < 0$ strictly at $\eta = 1$ for all $m \ge 3$ and $\rho \in (0, 1)$ (verified against direct $\binom{m}{2}$-word matrix sums for $m = 2,\dots,7$).

---

## Verification Summary

| Component | Command | Result |
|---|---|---|
| Pure-stdlib exact-$\mathbb{Q}$ Python verifier | `python -W error contributions/2026-12-01_strong-bmv-quantitative-stability/src/verify_strong_bmv_stability.py` | **EXIT 0**, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: dcac8cc9c421943c`, **`OVERALL: ALL PASS`** |
| Zero-dependency Lean 4.36.0 kernel | `lean -DwarningAsError=true contributions/2026-12-01_strong-bmv-quantitative-stability/lean/StrongBMVStability.lean` | **EXIT 0**, **9/9 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
