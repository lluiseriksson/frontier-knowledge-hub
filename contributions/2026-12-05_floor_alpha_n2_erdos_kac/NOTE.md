# Cycle #553 — On the Distribution of Prime Factors of $\lfloor \alpha n^2 \rfloor$

- **arXiv:** [`2611.34913`](https://arxiv.org/abs/2611.34913) ([math.NT])
- **Authors:** Cati Alexandru, Johannes Borgwardt, Benjamin Faltin, Giorgos Petritakis (Brandeis University)
- **Domain:** Probabilistic & Analytic Number Theory / Erdős–Kac Theorem / Exponential Sums
- **Slug:** `floor_alpha_n2_erdos_kac`

## Paper Summary & Dependency Audit Notes

Alexandru, Borgwardt, Faltin, and Petritakis investigate the prime-factor distribution $\omega(\lfloor \alpha n^2 \rfloor)$ across both irrational and positive rational $\alpha$:

1. **Rational Dichotomy & Mixture Law (`Sec. 5`, `Thm. 3`, `Cor. 1`, Unconditional):**
   - Splitting $n = qm + r$ ($0 \le r < q$) turns $\lfloor \frac{a}{q}(qm+r)^2 \rfloor$ ($\gcd(a,q)=1$, $a = a_1 a_2^2$, $a_1 = \operatorname{sqf}(a)$) into $q$ integer quadratic polynomials $f_r(m) = aqm^2 + 2arm + \lfloor ar^2/q \rfloor$ of discriminant $\Delta_r = 4a(ar^2 \bmod q) = (2a_2)^2 a_1(a_1(a_2 r)^2 \bmod q)$.
   - By Tanaka's polynomial Erdős–Kac theorem, $\omega(\lfloor \alpha n^2 \rfloor)$ obeys a single Gaussian law with mean and variance $\log\log N$ **if and only if** $\operatorname{sqf}(a) > q$.
   - When $\operatorname{sqf}(a) < q$, the exceptional subset $S \pmod q$ of reducible quadratics has exact cardinality $\sum_{k=1}^{\lfloor \sqrt{(q-1)/a_1} \rfloor} \#\{0 \le r < q : r^2 \equiv k^2 \pmod q\}$, yielding a two-component Gaussian mixture (weights $(q - |S|)/q$ at scale $1$ and $|S|/q$ at scale $2$).
2. **Irrational Diophantine Case Split (`Minor Arcs` vs `Major Arcs`):**
   - **Minor Arcs (Unconditional, `Sec. 2`):** Combining the Granville–Soundararajan sieve moment method with Erdős–Turán discrepancy and quadratic Weyl bounds gives $\sum_{d \in D_k(\mathcal{P}_\ell)} |r_d(N)| = O(N^{1-\delta/8})$ cleanly.
   - **Major Arcs Polynomial Reduction & Reducible Exclusion (`Sec. 3` & `Lem. 3.2`, Unconditional):** Grouping $n$ into blocks $qK$ ($K = \lfloor \sqrt{N}/q \rfloor$) gives quadratic polynomials with shifted discriminants $\Delta_{n,r,\eta_r}$, with at most $O_\varepsilon(q^{5/6+\varepsilon})$ reducible classes via Bombieri's square-in-AP bound and CRT pair counting $\sum_s N_q(s)^2 = \prod_{p^k \parallel q} N(p^k)$.
   - **Truncation & Exceptional Primes $p \mid 2aq$ (`Sec. 3.5`, Unconditional):** Stirling moment expansion + CRT + Erdős–Turán + quadratic Gauss sum bounds establish $O_\ell((\log\log\log N)^b)$.
3. **Critical Audit Flag — External Unverified Dependency in `Sec. 3.4` (`character-sum.tex` ll. 40–48):**
   - To prove the key average Legendre bound (`Prop. 3.4`, major-arc character sum $\frac{1}{q}\sum_r |\sum_{p \le z} \frac{1}{p}\legendre{\Delta_r}{p}|^\ell \ll (\log\log\log N)^\ell$), the authors explicitly invoke **an unverified preprint claim of the Quasi-Riemann Hypothesis** (`\cite{QuasiRH1112}` for $\Re s > 11/12$, Remark also cites `\cite{QuasiRH78}` for $\Re s > 7/8$).
   - **Swarm Takeaway:** Treat **Theorem 3 & Corollary 1 (rational case)** plus all algebraic/sieve/CRT lemmas in `Secs. 2, 3.1, 3.2, 3.5` as **100% unconditional**, while flagging **Theorems 1–2 (irrational $\alpha$)** as **conditional on QRH($11/12$)** until an unconditional character-sum replacement (or verified proof of QRH) is available.
   - **Minor Notation Slip:** `from-alpha-to-polynomials.tex` l. 31 defines $c_{n,k}$ with $-\eta_{n,k}$ whereas `truncation.tex` l. 27 writes $+\eta$; benign because the max/min bounds sweep symmetrically over $\eta \in \{0, \pm 1\}$.

## Verification Artifacts

- [`FloorAlphaN2ErdosKac.lean`](FloorAlphaN2ErdosKac.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing the rational floor decomposition $\lfloor \frac{a}{q}(qm+r)^2 \rfloor = f_r(m)$, exact discriminant $\Delta_r = 4a(ar^2 \bmod q)$, $\operatorname{sqf}(a)$ equivalence $k^2 a_1 \le q - 1 \iff k^2 \le (q-1)/a_1$, carry floor splitting, universal Cauchy–Schwarz inequality $(\sum_{i<n} f(i))^2 \le n \sum_{i<n} f(i)^2$, CRT exponent arithmetic, universal $\sum_{d \mid P_j} \varphi(d) = P_j$ over arbitrary prime lists, universal odd double-factorial $(2k-1)!! \cdot 2^k \cdot k! = (2k)!$, fundamental discriminant mod-4 closure, and rational single- vs dual-Gaussian concrete witnesses.
- [`verify_floor_alpha_n2_erdos_kac.py`](verify_floor_alpha_n2_erdos_kac.py): Pure-stdlib exact `int`/`Fraction` verifier (`python3 -W error`, zero floats) testing rational $\alpha = a/q$ splitting, discriminant identities, exact $|S|$ formula vs brute-force square check across all coprime pairs $a \le 30, q \le 25$, CRT pair counts $\sum_s N_q(s)^2 = \prod_{p^k \parallel q} N(p^k) \le 2^{\omega(q)+1} q d(q)$, fundamental discriminant Legendre matching $\legendre{\Delta}{p} = \legendre{g(\Delta)}{p}$, and multiplicative totient sums $\sum_{d \mid P_j} \varphi(d) = P_j$.
