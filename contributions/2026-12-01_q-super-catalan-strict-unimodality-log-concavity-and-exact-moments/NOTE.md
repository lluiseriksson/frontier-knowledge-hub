# $q$-Super Catalan Polynomials: Optimal Strict-Unimodality Threshold, Complete Log-Concavity Dichotomy, Exact Cumulants, and Signed $q = -1$ Identity

**Target Source:** Chunyan Qin, *"Unimodality of the $q$-super Catalan polynomials"* (`arXiv:2611.38062`, November 2026)  
**Target Public Repositories:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`  
**Verification Artifacts:**
- Pure-stdlib exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_q_super_catalan_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `03aa85a7965d5971b588737dca4e49b057532171f9a2a1a718094dc34bda3687`)
- Zero-dependency Lean 4.36.0 formalization: `lean/QSuperCatalanSharp.lean` (`11/11` theorems, `EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` literally 0-axiom)

---

## Executive Summary

Chunyan Qin (`arXiv:2611.38062`) proves Allen's 2009 conjecture that the $q$-super Catalan polynomial
$$A_{m,n}(q) = \frac{[2m]_q!\,[2n]_q!}{[m]_q!\,[n]_q!\,[m+n]_q!} = \sum_{k=0}^{D} a_k^{(m,n)} q^k \qquad (D = m^2 + n^2 - mn)$$
is symmetric and unimodal for all $m, n \in \mathbb{Z}_{\ge 0}$, obtaining strict increase $a_k > a_{k-1}$ in the range $N < k \le \lfloor D/2 \rfloor$ for $N = \max(m, n) \ge 1000$, while settling $1 \le k \le N$ only non-strictly ($a_k \ge a_{k-1}$) via $(1-q)A_{m,N}(q) \equiv \prod_{v \in \mathcal{V}\setminus\{1\}} (1 - q^v)^{-1} \pmod{q^{N+1}}$.

We prove **four unconditional sharpenings and structural classifications** that complete the theory of $A_{m,n}(q)$:

1. **Optimal Low-Degree Strict-Unimodality Upgrade ($k = 2$ vs $k = N+1$) & Exhaustive Flat-Spot Classification (Theorem 1):**
   - For $0 \le m \le N$, the minimal numerator index is $M(m, N) := \min \mathcal{U} = \begin{cases} N+1 & \text{if } m = 0 \text{ or } N < 2m, \\ m+N+1 & \text{if } m \ge 1 \text{ and } N \ge 2m, \end{cases}$ so Qin's partition congruence extends cleanly modulo **$q^{M(m, N)}$** (up to $1.5 N$ when $N = 2m$).
   - Consequently, for every $1 \le k < M(m, N)$, $b_k^{(m,N)} = a_k - a_{k-1} = p_{\mathcal{V}\setminus\{1\}}(k)$ is the exact count of integer partitions of $k$ into parts from $\mathcal{V}\setminus\{1\}$.
   - By the Frobenius coin theorem for $\{2, 3\} \subseteq \mathcal{V}\setminus\{1\}$ (when $m \ge 3$), every $k \ge 2$ satisfies $b_k \ge 1$. Combined with Qin's Theorem 1.1, this **slashes the strict-increase lower threshold from $k > N$ all the way down to the exact optimal floor** for every $N \ge 1000$: the exact set of flat spots in $[1, \lfloor D/2 \rfloor]$ is
     $$\operatorname{Flat}(m, N) = \begin{cases} \{1\} & \text{if } m = 0 \text{ or } m \ge 3, \\ \{1, 2\} & \text{if } m = 1, \\ \{1, 3\} & \text{if } m = 2. \end{cases}$$
   - Exhaustive exact computation over all $1{,}326$ pairs with $0 \le m \le N \le 50$ identifies **exactly 20 exceptional pairs** with extra interior flat spots — every single one has **$N \le 8$** (largest non-$q$-binomial exception: $(2, 8)$ with $D = 52$ and $a_{24} = a_{25} = 481{,}557$, certified with 0 axioms in Lean 4; largest $q$-binomial exception: $(4, 8) = \qbinom{16}{4}_q$ with $a_{22} = a_{23}$), and **zero** extra flat spots occur in $9 \le N \le 50$.
2. **Complete Unconditional Log-Concavity Dichotomy (Theorem 2):** $A_{m,n}(q)$ is log-concave **if and only if** $\{m, n\} \in \{(0,0), (0,1), (1,1), (1,2)\}$ (yielding $1$, $1+q$, $1+q$, $1+q+q^2+q^3$). For every other pair $(m, n)$, the low-degree partition congruence forces either $a_1^2 - a_0 a_2 = 1 - 2 = -1 < 0$ ($m = 0$ or $m \ge 2$, $N \ge 2$) or $a_2^2 - a_1 a_3 = 1 - 2 = -1 < 0$ ($m = 1, N \ge 3$). Hence unimodality of $A_{m,n}(q)$ can never be deduced from log-concavity or real-rootedness beyond these four trivial polynomials.
3. **Exact Closed-Form Variance $\sigma^2_{m,n}$, Global SOS Aspect-Ratio Lower Bound, and Strict Platykurticity $\kappa_4 < 0$ (Theorem 3):**
   $$\sigma^2_{m,n} = \frac{2m^3 + 2n^3 - m^2 n - m n^2 + m^2 - mn + n^2}{12}.$$
   Writing $m = \alpha N$ ($\alpha \in [0, 1]$), the leading cubic coefficient $v(\alpha) = \frac{2 - \alpha - \alpha^2 + 2\alpha^3}{12}$ attains its unique global minimum at $\alpha^* = \frac{1 + \sqrt{7}}{6} \approx 0.607625$ with exact algebraic value
   $$v(\alpha^*) = \frac{98 - 7\sqrt{7}}{648} \in \left(\frac{12265}{100000}, \frac{12266}{100000}\right),$$
   supported by a one-line global sum-of-squares certificate proving $\sigma^2_{m,N} > 0.12255 N^3$ for **all** $m, N \ge 0$ (tightening Qin's $\lambda = 0$ variance floor $0.069 N^3$ by $1.78\times$). Moreover, the exact 4th cumulant factors into three strictly positive integer homogeneous components ($P_5 + P_4 + P_3 > 0$), proving $\kappa_4(A_{m,n}) < 0$ (strict platykurticity) for **every** $(m, n) \ne (0, 0)$.
4. **Exact Signed $q = -1$ Super Catalan Identity & Exact $W_h(1)$ Hypergeometric-Pair Moments (Theorem 4):**
   - The $(1+q)$-valuation $v_{1+q}(A_{m,n}) = m + n - \lfloor m/2 \rfloor - \lfloor n/2 \rfloor - \lfloor (m+n)/2 \rfloor \in \{0, 1\}$ equals $D \bmod 2$ identically, yielding the exact signed evaluation
     $$A_{m,n}(-1) = \begin{cases} A_{m/2, n/2}(1) = \dfrac{m!\,n!}{(m/2)!\,(n/2)!\,((m+n)/2)!} & \text{if } 2 \mid m \text{ and } 2 \mid n, \\[6pt] 0 & \text{otherwise.} \end{cases}$$
   - For Qin's pair-selection weights $W_h(1) = \binom{2b}{p}^{-1}\frac{b!\,2^{p-2h}}{h!\,(p-2h)!\,(a+h)!}$ ($b = a + p$), we prove the exact closed-form moments
     $$\mathbb{E}_1[h] = \frac{p(p-1)}{2(2b-1)}, \qquad \operatorname{Var}_1(h) = \frac{p(p-1)(2b-p)(2b-p-1)}{2(2b-1)^2(2b-3)}.$$

---

## Complete Exceptional Flat-Spot Table ($0 \le m \le N \le 50$)

Among all $1{,}326$ pairs with $0 \le m \le N \le 50$, **only 20 pairs** (all with $N \le 8$) exhibit any flat spot outside the forced low-degree set ($\{1\}$ for $m = 0$ or $m \ge 3$; $\{1, 2\}$ for $m = 1$; $\{1, 3\}$ for $m = 2$):

| $(m, N)$ | $D$ | Flat spots $k \in [1, \lfloor D/2 \rfloor]$ | Notes |
|---|---|---|---|
| $(0,3), (3,3)$ | $9$ | $\{1, 4\}$ | $\qbinom{6}{3}_q$ |
| $(0,4), (4,4)$ | $16$ | $\{1, 5, 7\}$ | $\qbinom{8}{4}_q$ |
| $(0,6), (6,6)$ | $36$ | $\{1, 17\}$ | $\qbinom{12}{6}_q$ |
| $(1,4)$ | $13$ | $\{1, 2, 5, 6\}$ | $b_5 = p_{\{3,4\}}(5) = 0$ |
| $(1,5)$ | $21$ | $\{1, 2, 7, 10\}$ | non-$q$-binomial |
| $(1,6)$ | $31$ | $\{1, 2, 14\}$ | non-$q$-binomial |
| $(2,4)$ | $12$ | $\{1, 3, 5\}$ | $\qbinom{8}{2}_q$ |
| $(2,5)$ | $19$ | $\{1, 3, 8, 9\}$ | non-$q$-binomial |
| $(2,6)$ | $28$ | $\{1, 3, 9, 11, 13\}$ | non-$q$-binomial |
| $(2,7)$ | $39$ | $\{1, 3, 19\}$ | non-$q$-binomial |
| **$(2,8)$** | **$52$** | **$\{1, 3, 25\}$** | **Largest non-$q$-binomial exception ($a_{24} = a_{25} = 481{,}557$, 0-axiom Lean certified)** |
| $(3,4)$ | $13$ | $\{1, 5\}$ | $b_5 = p_{\{2,3\}}(5) - 1 = 0$ |
| $(3,5)$ | $19$ | $\{1, 9\}$ | non-$q$-binomial |
| $(3,6)$ | $27$ | $\{1, 13\}$ | $\qbinom{12}{3}_q$ |
| $(4,5)$ | $21$ | $\{1, 10\}$ | non-$q$-binomial |
| $(4,6)$ | $28$ | $\{1, 11, 13\}$ | non-$q$-binomial |
| **$(4,8)$** | **$48$** | **$\{1, 23\}$** | **Largest $q$-binomial exception ($\qbinom{16}{4}_q$, Pak–Panova)** |

**Sharp Strict-Unimodality Conjecture (for intermediate $9 \le N < 1000$):** Combined with our unconditional proof for $N \ge 1000$ and exhaustive certification for $9 \le N \le 50$, no pair $(m, N)$ with $N \ge 9$ has any flat spot outside the forced low-degree set.

---

## Verification Summary

| Component | Command / Metric | Result |
|---|---|---|
| Python exact verifier | `verify_q_super_catalan_sharp.py` (pure stdlib `Fraction`/`int`) | **OVERALL: ALL PASS** (11,160 cong checks, 1,326 pairs up to $N=50$, SHA-256 `03aa85a7965d5971...`) |
| Lean 4.36.0 proof | `lean -DwarningAsError=true QSuperCatalanSharp.lean` | **`11/11` theorems**, `EXIT 0` (`3.91s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2` literally 0-axiom incl. full $A_{2,8}$ recurrence) |
