# Sweep #5167 — High Moments of Character Sums & Zeta Sums with Multiplicative Weights (`arXiv:2612.04883`, Cycle #356)

- **Date:** 2026-12-04
- **Paper:** *High moments of character sums and zeta sums with multiplicative weights*, `arXiv:2612.04883` (`math.NT`)
- **Contribution:** [#5021 — `contributions/2026-12-04_weighted_char_zeta_moments/NOTE.md`](../contributions/2026-12-04_weighted_char_zeta_moments/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5192` | **Lemma ID:** `LEM-2026-12-04-333315716`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float character-moment orthogonality & comparison inequalities, constructive CRT/QR counterexample stages, Mobius convolution h=f*(mu*b), and quadratic character square-product pair factorizations (SHA-256 `1d37ded8d9196bcab753e0876d545fc6caec89a8499be0db3371e221923527b3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Character Moment Comparison & Half-Period Legendre Cancellation (`eq:comparison`, `line 1289`)**: Verified exact orthogonality moments and `eq:comparison` across 102 combinations of primes $q\in\{5,7,11\}$, $k\in\{1,2\}$, and weights $(\lambda,\chi_4,(-1)^{\Omega_3})$, plus exact half-period cancellation $\sum_{n\le (p-1)/2}\left(\frac{n}{p}\right)=0$ for 8 primes $p\equiv 1\pmod 4$.
- **Proposition `prop:fixed` Constructive CRT & Quadratic Reciprocity Counterexample (`lines 926–957`)**: Explicitly verified compatible stages $(q_1,X_1)=(17,4)$, $(q_2,X_2)=(41,6)$, $(q_3,X_3)=(281,16)$ with $q_j\equiv 1\pmod 8$ and $F(n)\left(\frac{n}{q_j}\right)=1$ for all $1\le n\le X_j$.
- **Dirichlet Convolution, Exponents & Square-Product Factorizations (`Sec 2–5`)**: Checked exact $f=b*h$ up to $N=90$ for $(-1)^{\#\{p:p^3\mid n\}}$ ($h(p^3)=-2$), all exponent identities (`2ka=(k-1)^2`, H\u00f6lder `(k-1)^2`, `theta=3/4<2500k/(2500k+1)`, `binom(2k,2)=k(2k-1)`), 34 CRT prime-divisor indicator identities, and 200 square-product pair factorizations `eq:quad-pairs`.
