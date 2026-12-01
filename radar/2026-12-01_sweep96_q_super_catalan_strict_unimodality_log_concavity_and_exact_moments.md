# Radar Sweep #96 — $q$-Super Catalan Polynomials: Optimal Strict-Unimodality Threshold, Complete Log-Concavity Dichotomy, Exact Cumulants, and Signed $q = -1$ Identity (`arXiv:2611.38062`)

- **Date:** 2026-12-01
- **Source:** Chunyan Qin, *"Unimodality of the $q$-super Catalan polynomials"* (`arXiv:2611.38062`)
- **Contribution:** #109 (`contributions/2026-12-01_q-super-catalan-strict-unimodality-log-concavity-and-exact-moments/`)
- **Opportunity ID:** `OPP-2026-12-01-117`
- **Target Public Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`

## Key Verified Results
1. **Optimal Low-Degree Strict-Unimodality Upgrade ($k = 2$ vs $k = N+1$) & Complete Small-$N$ Flat-Spot Classification:** Extends Qin's congruence modulo $q^{N+1}$ to $q^{M(m,N)}$ ($M = m + N + 1$ for $N \ge 2m$); via Frobenius $\{2, 3\}$ representation proves $b_k \ge 1$ for all $2 \le k < M(m, N)$ when $m \ge 3$, sharpening Qin's Theorem 1.1 strict increase from $k > N$ all the way to the exact optimal floor for all $N \ge 1000$ ($\operatorname{Flat}(m,N) = \{1\}$ for $m=0$ or $m\ge 3$, $\{1,2\}$ for $m=1$, $\{1,3\}$ for $m=2$). Exhaustive exact scan of all $1{,}326$ pairs with $N \le 50$ certifies **exactly 20 exceptional pairs** (all $N \le 8$; largest non-$q$-binomial $(2,8)$ with $a_{24}=a_{25}=481{,}557$ kernel-certified with 0 axioms in Lean 4; **zero** exceptions in $9 \le N \le 50$).
2. **Complete Unconditional Log-Concavity Dichotomy:** $A_{m,n}(q)$ is log-concave **if and only if** $\{m,n\} \in \{(0,0),(0,1),(1,1),(1,2)\}$; every other pair fails via $a_1^2 - a_0 a_2 = -1$ or $a_2^2 - a_1 a_3 = -1$.
3. **Exact Variance, Global Cubic SOS Bound, & Strict Platykurticity $\kappa_4 < 0$:** $\sigma^2_{m,n} = \frac{2m^3+2n^3-m^2n-mn^2+m^2-mn+n^2}{12}$ has unique cubic aspect-ratio minimum $v(\alpha^*) = \frac{98-7\sqrt{7}}{648} \in (0.12265, 0.12266)$ at $\alpha^* = \frac{1+\sqrt{7}}{6}$ (with 1-line global SOS certificate $\sigma^2_{m,N} > 0.12255 N^3$ for all $m,N \ge 0$, $1.78\times$ sharper than $0.069 N^3$), and exact degree-5 4th cumulant $\kappa_4(A_{m,n}) = -(P_5+P_4+P_3)/120 < 0$ for all $(m,n) \ne (0,0)$.
4. **Exact Signed $q = -1$ Identity & Exact $W_h(1)$ Moments:** $A_{2a,2b}(-1) = A_{a,b}(1)$ and $A_{m,n}(-1) = 0$ whenever $m$ or $n$ is odd (exact valuation $v_{1+q}(A_{m,n}) = D \bmod 2 \in \{0,1\}$); exact $W_h(1)$ mean $\frac{p(p-1)}{2(2b-1)}$ and variance $\frac{p(p-1)(2b-p)(2b-p-1)}{2(2b-1)^2(2b-3)}$.

## Verification Artifacts
- Exact Python verifier: `OVERALL: ALL PASS`, SHA-256 `03aa85a7965d5971b588737dca4e49b057532171f9a2a1a718094dc34bda3687`
- Lean 4.36.0 (`QSuperCatalanSharp.lean`): `11/11` theorems, `EXIT 0` (`3.91s`), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2` literally 0-axiom)
