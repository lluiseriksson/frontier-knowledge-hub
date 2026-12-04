# arXiv:2612.04883 — High Moments of Character Sums and Zeta Sums with Multiplicative Weights

- **Paper:** *High moments of character sums and zeta sums with multiplicative weights* (`arXiv:2612.04883`, `math.NT`, Zikang Dong, Weijia Wang, Hao Zhang, Shengbo Zhao)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #356
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float character-moment orthogonality + CRT/QR counterexample + Dirichlet convolution & square-product factorization verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Exact Character-Moment Comparison & Legendre Cancellation (`eq:comparison`, `line 1289`):**
   - Verified exact orthogonality formula for $\M_{2k}(c; q, x)$ (`k=1,2`, $q \in \{5,7,11\}$) across Liouville $\lambda$, $\chi_4$, and $(-1)^{\Omega_3(n)}$, confirming `102` comparison inequality checks (`eq:comparison`).
   - Verified exact half-period Legendre sum cancellation $\sum_{n=1}^{(p-1)/2}\left(\frac{n}{p}\right)=0$ for primes $p \equiv 1 \pmod 4$ (`8` primes up to $p = 61$).

2. **Proposition `prop:fixed` Constructive CRT + Quadratic Reciprocity Counterexample (`lines 926–957`):**
   - Constructed concrete compatible stages $(q_1, X_1)=(17, 4)$, $(q_2, X_2)=(41, 6)$, $(q_3, X_3)=(281, 16)$ satisfying $q_j \equiv 1 \pmod 8$, quadratic reciprocity compatibility across all primes $\le 16$, and exact $F(n)\left(\frac{n}{q_j}\right) = 1$ throughout $1 \le n \le X_j$.

3. **Dirichlet Convolution `h = f * (\mu b)`, Moment Exponents & Square-Product Decomposition (`Sec 2–5`):**
   - Verified exact Möbius inversion $f = b * h$ up to $N = 90$ for the Corollary 1.3 example $(-1)^{\#\{p:p^3\mid n\}}$ ($h(p)=h(p^2)=0$, $h(p^3)=-2$, $h(p^4)=0$).
   - Verified exponent identities $2ka=(k-1)^2$, Hölder $(k-1)^2$, $\theta = \frac{3}{4} < \frac{2500k}{2500k+1}$, $\binom{2k}{2}=k(2k-1)$ for $k=3..11$, `34` CRT prime-divisor indicator identities, and `200` square-product pair factorizations $n_i = t_i^2 \prod_{j\ne i} b_{ij}$ (`eq:quad-pairs`).

## Artifacts
- Zero-float Python verifier: [`verify_weighted_char_zeta_moments.py`](verify_weighted_char_zeta_moments.py)
- Deterministic JSON certificate: [`cert_weighted_char_zeta_moments.json`](cert_weighted_char_zeta_moments.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`WeightedCharZetaMoments.lean`](WeightedCharZetaMoments.lean)
