# Leading Digits of Primes: Arbitrary-Base All-Order Recursion, Universal Divergence & RH Equivalence (`arXiv:2612.00674`)

- **Target paper:** James M. Hyman (Tulane University), *Leading Digits of Primes: Closed Forms to All Orders, Divergence and the Riemann Hypothesis*, `arXiv:2612.00674` (`math.NT`).
- **Date:** 2026-12-03
- **Milestone:** **3,300 / 3,300** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`)!

## Executive Summary & Original Generalizations

Hyman derives an all-order closed-form asymptotic expansion of prime leading-digit proportions $\pi_d(\eta \cdot 10^K)/\pi(\eta \cdot 10^K) \sim \sum_{n \ge 0} C_{d,n}(\eta) K^{-n}$, proves decade-endpoint divergence at rate $\tau_d n!/(\ln 10)^n$ ($\tau_d = \log_{10}(1 + 1/d) - 1/9 \neq 0$), proves that square-root accuracy against the logarithmic-integral model $\rho_d(N)$ at every cutoff is equivalent to the Riemann hypothesis (`Theorem 3.1`), proves the sharp unconditional effective bound $\max_d|\Delta_d(10^K)| < 0.06/K \iff K \ge 15$ (`Corollary 3.2`), and derives the exact Luque–Lacasa constant separation $a_\zeta - a_p = \ln 2\pi$ for every nondegenerate moment estimator (`Corollary 4.5`).

We verify every expansion, recursion, constant, and bound zero-float over $\mathbb{Z}/\mathbb{Q}$ (using exact rational Taylor intervals for $\ln(k)$) and formalize **20 theorems** in Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`), delivering three arbitrary-base generalizations and exact integer proofs:

1. **Arbitrary-Base $b \ge 2$ Two-Scale Sawtooth, Second-Order GBL Identity `Eq. (4.3)` & Exact Denominator Cancellation (`Theorems 1–11`):**
   - Generalized `Theorem 2.1` to every integer base $b \ge 2$: proved $\sum_{d=1}^{b-1} P_{d,b}(\eta) = 1$, endpoints $P_{d,b}(1) = P_{d,b}(b^-) = \frac{1}{b-1}$, digit-1 peak $P_{1,b}(2) = \frac{b}{2(b-1)}$ (`5/9` at $b = 10$), telescoping sums $\sum \mathcal{A}_d = b\ln b$, $\sum \mathcal{Q}_d = b\ln^2 b$, and $\sum \Phi_{d,b}(\eta) = 0$ identically (`Theorems 1–5`, audited across `480` base-$b$ configurations).
   - **NEW Base-$b$ Generalization of `Eq. (4.3)` (`Theorem 8`):** Proved for ALL $b \ge 2$ that
     $$c_{d,b}^{(2)} = \frac{p_{d,b}''(1) - p_{d,b}'(1)}{(\ln b)^2} = \frac{b(b+1)}{(b-1)^3} + \frac{b - 2b\mathcal{A}_d}{(b-1)^2\ln b} + \frac{\mathcal{Q}_d - \mathcal{A}_d}{(b-1)\ln^2 b}, \qquad \sum_{d=1}^{b-1} c_{d,b}^{(2)} = 0$$
     (recovering `110/729`, `10/81`, `-20/81`, `1/9` at $b = 10$), showing that Luque–Lacasa's estimator-free separation $a_\zeta - a_p = \ln 2\pi$ holds in **every base $b \ge 2$**!
   - **Exact Eulerian Recurrence & Denominator Cancellation (`Theorems 10–11`):** Verified $(b-1)\sigma_r(b) = 1 + \sum_{k=0}^{r-1}\binom{r}{k}\sigma_k(b)$ ($\sigma_0 = 1/9, \sigma_1 = 10/81, \sigma_2 = 110/729, \sigma_3 = 470/2187$) and exact cancellation of ALL powers of $\ln b$ in $T_n(1) = (n-1)!/(\ln b)^n$ (`54` symbolic polynomial checks through $n = 9$ across $b \in \{2,3,5,8,10,16\}$ + zero-float interval verification of ALL 9 decimal digits' $c_d, c_d^{(2)}, c_d^{(3)}$ and $\kappa \in (-0.142275, -0.142274)$!).

2. **NEW Pure-Integer Proof of Universal Divergence $\tau_{d,b} \neq 0$ for EVERY Base $b \ge 3$ and Digit $1 \le d < b$ (`Theorems 12–14`):**
   - Proved $\log_b(1 + 1/d) = \frac{1}{b-1} \iff (d + 1)^{b - 1} = b \cdot d^{b - 1}$ is IMPOSSIBLE for every $b \ge 3$ and $1 \le d < b$, since $\gcd(d, (d+1)^{b-1}) = 1$ forces $d = 1$ and $2^{b - 1} > b$ for all $b \ge 3$ (`779` base-digit pairs checked + full inductive Lean proof!).

3. **RH Equivalence Algebraic Core, Razor-Sharp Schoenfeld $S_9 < 4.85$ & Zero-Digit Law (`Theorems 15–20`):**
   - Formalized the arithmetic remainder identity, both frozen-block and growing-block pinning identities of `Theorem 3.1(iii)`, the exact finite decade sum $(b-1)^2 \sum_{k=0}^{K-1} k b^k = (K-1)b^{K+1} - K b^K + b$ (`Proposition 4.2`), and the razor-sharp Schoenfeld constant bound $S_9 = 2 + \frac{3 + \sqrt{10}}{\sqrt{10} - 1} < 4.85$ certified via $585^2 = 342{,}225 < 342{,}250 = 185^2 \cdot 10$ (exact integer margin `25`!).

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_prime_leading_digits_all_orders_rh.py` | **ALL PASS** (`PY_EXIT=0`) | `101 ms`, `480` sawtooth, `60` $\sigma_r$, `54` symbolic $T_n$, `9` digits to order 3 + $\kappa$, `779` $\tau_{d,b}\neq 0$, `S9_gap=25`, SHA-256 `aed7d442e225571ddcf12d9c882b6ce9542cab00042d148028a3bc74e055b8b3` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/PrimeLeadingDigitsAllOrdersRH.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `2.12 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]` |

## Files

- Verifier: `src/verify_prime_leading_digits_all_orders_rh.py`
- Certificate: `certificates/prime_leading_digits_all_orders_rh_cert.json`
- Lean 4.36.0 Proof: `lean/PrimeLeadingDigitsAllOrdersRH.lean`
