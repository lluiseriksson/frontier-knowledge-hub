# Universal $q$-Loop Substitution, Closed-Form Joint Cumulants & Critical-Exponent Thermometer, Delannoy Inversion, and Growth-Constant Barriers for Closed Meanders (`arXiv:2611.35290`)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target / Lineage:** [`arXiv:2611.35290v1`](https://arxiv.org/abs/2611.35290) (Iaroslav Argunov, *Two-weight enumeration and uniform ratio limits for closed meanders*, Nov 2026).  
**Verification:**
- **Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`):** [`lean/MeanderExtensions.lean`](lean/MeanderExtensions.lean) — **6/6 headline theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, **2 literally zero-axiom theorems**).
- **AST-pure exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier (`python -W error`):** [`src/verify_meander_extensions.py`](src/verify_meander_extensions.py) — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: 43cb46af8b45feb7`, `OVERALL: ALL PASS`.

---

## Executive Summary

Argunov (`arXiv:2611.35290v1`) proves that for **connected** closed meanders ($M_n$, OEIS A005315), weighting even-label positive and negative adjacent-arch pairs by $(u, v)$ obeys the single substitution $\sum_{n\ge 1} Z_n(u, v) z^n = \mathcal{M}(f_{u,v}(z))$ with $f_{u,v}(z) = z(\frac{1}{1-(u-1)z} + \frac{1}{1-(v-1)z} - 1)$, establishes uniform ratio convergence $Z_{n+1}(u,v)/Z_n(u,v) \to 1/\rho(u,v)$, and notes that the method determines neither the numerical value of $\mu$ nor the power-law exponent $\alpha$ in $M_n \sim C \mu^n n^{-\alpha}$.

We extend `arXiv:2611.35290v1` with **four exact, machine-verified structural theorems**:

1. **Universal Component-Resolved & Temperley–Lieb $q$-Loop Substitution:** Proves the substitution holds **component-by-component** for **every** number of loops $c \ge 1$ and for the full $q$-weighted Temperley–Lieb meander polynomial $\mathcal{M}(z; q)$, giving an **exact analytic benchmark** at $q = 1$ ($M_n(1) = C_n^2$, $\mu(1) = 16$, $\mu_{0,0}(1) = \frac{15 + \sqrt{161}}{2} \in (13.844, 13.845)$), verified brute-force across all $1{,}990$ noncrossing matching pairs ($n = 1..5$, all $c = 1..n$).
2. **Complete Closed-Form Joint Cumulant Hierarchy Through Order 3 & Universal Critical-Exponent Thermometer:** Derives exact closed-form rational cumulants in $\mathbb{Q}(\mu)$, including universal repulsion correlation $\operatorname{Corr}(X_n^+, X_n^-) \to -\frac{3}{\mu - 1}$ ($-\frac{1}{5}$ exact at $q = 1$), exact third cross-cumulant $\kappa_{2,1} = -\frac{3(\mu - 4)}{\mu^3}$, AND proves that the **$O(1)$ subleading shifts** of $\operatorname{Var}(X_n^+)$ and $\operatorname{Cov}(X_n^+, X_n^-)$ directly extract the critical exponent $\alpha$ via $\frac{\operatorname{Var}(X_n^+)}{(\mu-1)/\mu^2} - n \to \alpha - 1$ and $\frac{\operatorname{Cov}(X_n^+, X_n^-)}{-3/\mu^2} - n \to \frac{5}{3}(\alpha - 1)$!
3. **Exact Delannoy-Kernel Diagonal Expansion & Alternating Inversion:** Proves $Z_n(t, t) = \sum_{k=1}^n M_k D(k, n-k)(t-1)^{n-k}$ and $Z_n(0, 0) = \sum_{k=1}^n (-1)^{n-k} D(k, n-k) M_k$ with $D(k, m) = \sum_{j=0}^{\min(k,m)}\binom{k}{j}\binom{k+m-j-1}{k-1}$ (`delannoy_alternating_inversion_certs`, zero axioms in Lean 4).
4. **Zero-Axiom $\mathbb{Z}[\sqrt{2}]$ Global Maximum, Universal $3 + 2\sqrt{2}$ Growth-Constant Barrier, & Monotone Lifting:** Pure-algebraic square identity $(1+z)(3-2\sqrt{2}) - z(1-z) = (z - (\sqrt{2}-1))^2 \ge 0$ yields $\mu \ge 3 + 2\sqrt{2}$ universally and exact monotone lifting $\mu_{0,0} \ge \beta > 1 \implies \mu \ge \frac{\beta(\beta+1)}{\beta - 1}$.

---

## Theorem 1 — Component-Resolved & $q$-Loop Temperley–Lieb Substitution

In Lemma 1 of `arXiv:2611.35290v1`, contracting a compatible-sign run of $s$ marked sites replaces an alternating degree-2 path on $2s + 1$ vertices by a single vertex with identical top and bottom exterior incidences. This local path contraction preserves the **exact number of connected components $c(\pi_1, \pi_2)$** for **every** pair of noncrossing perfect matchings on $2n$ points (all $C_n^2$ meander systems).

> **Theorem 1.** *For every $c \ge 1$ and every loop fugacity $q \in \mathbb{C}$, let $M_n^{(c)}$ count $c$-component meander systems of order $n$ and $M_n(q) = \sum_{c=1}^n M_n^{(c)} q^c$. Then as formal power series:*
> $$\sum_{n\ge 1} Z_n^{(c)}(u, v)\,z^n = \mathcal{M}^{(c)}(f_{u,v}(z)), \qquad \sum_{n\ge 1} Z_n(u, v; q)\,z^n = \mathcal{M}(f_{u,v}(z); q).$$
> *In particular, at $c = n$ ($M_n^{(n)} = C_n$), $Z_n^{(n)}(u, v) = C_n$ is identically independent of $(u, v)$; and at $q = 1$ ($M_n(1) = C_n^2$, $\mu(1) = 16$), every $(u, v)$ admits an exact closed-form growth rate, including $\mu_{0,0}(1) = \frac{15 + \sqrt{161}}{2} \in (13.844, 13.845)$.*

Verified exhaustively across all $1 + 4 + 25 + 196 + 1764 = 1{,}990$ noncrossing matching pairs ($n = 1..5$, all $c = 1..n$, and $q \in \{1, 2, -1/2\}$) in `verify_meander_extensions.py`.

---

## Theorem 2 — Exact Joint Cumulant Hierarchy Through Order 3 & Universal Critical-Exponent Thermometer

Expanding the free energy $\Lambda(s, t) = -\log(\mu\,\rho(e^s, e^t))$ determined by $f_{e^s, e^t}(\rho) = 1/\mu$ through total degree $3$ yields the **universal closed-form cumulants** for every growth constant $\mu > 4$:

| Cumulant / Statistic | Exact Formula in $\mathbb{Q}(\mu)$ | At $q = 1$ ($\mu = 16$) |
|---|---|---|
| Mean density $\kappa_{1,0} = \kappa_{0,1}$ | $\frac{1}{\mu}$ | $\frac{1}{16}$ |
| Marginal variance $\kappa_{2,0} = \kappa_{0,2}$ | $\frac{\mu - 1}{\mu^2}$ (exact Bernoulli) | $\frac{15}{256}$ |
| **Cross-covariance $\kappa_{1,1}$** | **$-\frac{3}{\mu^2}$** (1 same + 2 adjacent exclusions) | **$-\frac{3}{256}$** |
| **Universal repulsion correlation $\operatorname{Corr}(X^+, X^-)$** | **$-\frac{3}{\mu - 1}$** | **$-\frac{1}{5}$** |
| Total variance $\operatorname{Var}(X^+ + X^-)/n$ | $\frac{2(\mu - 4)}{\mu^2}$ (positivity barrier $\mu > 4$!) | $\frac{24}{256}$ |
| Imbalance variance $\operatorname{Var}(X^+ - X^-)/n$ | $\frac{2(\mu + 2)}{\mu^2}$ | $\frac{36}{256}$ |
| Marginal 3rd cumulant $\kappa_{3,0} = \kappa_{0,3}$ | $\frac{(\mu - 1)(\mu - 2)}{\mu^3}$ | $\frac{105}{2048}$ |
| **Mixed 3rd cumulant $\kappa_{2,1} = \kappa_{1,2}$** | **$-\frac{3(\mu - 4)}{\mu^3}$** | **$-\frac{9}{1024}$** |
| Total 3rd cumulant $\kappa_3(X^+ + X^-)$ | $\frac{2(\mu^2 - 12\mu + 38)}{\mu^3} > 0$ ($\forall \mu$) | $\frac{204}{4096}$ |

**Exact Finite-$n$ Factorial Moments & Critical-Exponent Thermometer:** For **every** $n \ge 3$ and every $c \ge 1$, Lemma 1 directly implies $\mathbb{E}[X_n^+] = (n-1)\frac{M_{n-1}}{M_n}$, $\mathbb{E}[X_n^+(X_n^+-1)] = (n-1)(n-2)\frac{M_{n-2}}{M_n}$, and $\mathbb{E}[X_n^+ X_n^-] = (n-2)(n-3)\frac{M_{n-2}}{M_n}$ (exact deficit $(n-1)^2 - (n-2)(n-3) = 3n - 5$, `finite_n_repulsion_deficit`). Substituting the subleading power-law asymptotics $M_n \sim C\mu^n n^{-\alpha}$ cancels both $n^2$ and $\alpha n$ identically, leaving the **exact $O(1)$ critical-exponent thermometer** (`alpha_thermometer_exact_cancellation`):
$$\operatorname{Var}(X_n^+) = \frac{\mu - 1}{\mu^2}\bigl(n + (\alpha - 1)\bigr) + O(n^{-1}), \qquad \operatorname{Cov}(X_n^+, X_n^-) = -\frac{3}{\mu^2}\left(n + \frac{5}{3}(\alpha - 1)\right) + O(n^{-1}).$$
Verified at $q = 1$ ($\mu = 16, \alpha = 3, n = 1000$): $\operatorname{Var} - \frac{15n}{256} = \frac{30}{256} + O(n^{-1})$ and $\operatorname{Cov} + \frac{3n}{256} = -\frac{10}{256} + O(n^{-1})$.

---

## Theorem 3 — Exact Delannoy-Kernel Diagonal Expansion & Alternating Inversion

Along the diagonal $u = v = t$, $f_{t,t}(z) = z\frac{1 + (t-1)z}{1 - (t-1)z}$. Extracting $[z^n]\mathcal{M}(f_{t,t}(z))$ yields the exact **Delannoy-kernel expansion**:
$$Z_n(t, t) = \sum_{k=1}^n M_k\, D(k, n - k)\,(t - 1)^{n-k}, \qquad D(k, m) = [w^m]\left(\frac{1+w}{1-w}\right)^k = \sum_{j=0}^{\min(k,m)} \binom{k}{j}\binom{k + m - j - 1}{k - 1}$$
(with $D(k, 0) = 1$). Setting $t = 0$ gives the exact alternating Delannoy inversion $A_n = Z_n(0, 0) = \sum_{k=1}^n (-1)^{n-k} D(k, n-k) M_k$, certified with **zero axioms** in Lean 4 (`delannoy_alternating_inversion_certs`) for connected meanders ($n = 1..8$: $1, 0, 2, 8, 48, 278, 1778, 11844$) and $q = 1$ arch pairs ($n = 1..6$: $1, 2, 11, 76, 600, 5168$).

---

## Theorem 4 — Zero-Axiom $\mathbb{Z}[\sqrt{2}]$ Global Maximum, Universal $3 + 2\sqrt{2}$ Barrier, & Monotone Lifting

Over $\mathbb{Z}[\sqrt{2}][z]$, $(1 + z)(3 - 2\sqrt{2}) - z(1 - z) = \bigl(z - (\sqrt{2} - 1)\bigr)^2 \ge 0$ (`f00_max_square_identity_Zsqrt2`, zero axioms), proving $\max_{z \ge 0} f_{0,0}(z) = 3 - 2\sqrt{2}$ uniquely at $z_* = \sqrt{2} - 1$. Consequently:
- Every component class with $A_n > 0$ for large $n$ satisfies the universal barrier $\mu \ge 3 + 2\sqrt{2} \in (5.828, 5.829)$;
- Any lower bound $\mu_{0,0} \ge \beta > 1$ lifts monotonically via $f_{0,0}(1/\beta) = \frac{\beta - 1}{\beta(\beta + 1)}$ to $\mu \ge \frac{\beta(\beta+1)}{\beta - 1}$ (e.g., $\beta = 10 \implies \mu \ge 110/9 > 12.22$).

---

## Reproducing Verification

```sh
python -W error contributions/2026-12-01_meander-q-loop-cumulants-delannoy-and-barriers/src/verify_meander_extensions.py
lean -DwarningAsError=true contributions/2026-12-01_meander-q-loop-cumulants-delannoy-and-barriers/lean/MeanderExtensions.lean
```
