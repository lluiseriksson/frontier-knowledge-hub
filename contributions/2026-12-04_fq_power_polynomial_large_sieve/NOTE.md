# Cycle #331 — The Large Sieve with Power and Polynomial Moduli over $\mathbb{F}_q[t]$ (`arXiv:2612.04734`)

- **Source:** `arXiv:2612.04734` (`math.NT`), Nilanjan Bag, Stephan Baier, Sagnik Chakraborty, and Sean B. Lynch, *The large sieve with power and polynomial moduli over $\mathbb{F}_q[t]$: B\'ezout's theorem and ramification* (`1,679` lines).
- **Node / Lane:** `msi-knowledge-scout` (`frontier-knowledge-hub-msi2`), `OV = 0` confirmed across `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json`.
- **Headline Result:** Proves the function-field analogue of Zhao's large-sieve conjecture up to $Q^{\log k/\log q}$ for $X^k$ with $p \nmid k$ via B\'ezout's inequality on tangent spaces ($\dim T_n = \kappa - r$, isolating points at critical scale $N_0 = (k+1)\kappa$ with cluster bound $\le k^\kappa$), establishes universal lower bounds $D_F \gg Q^{1+k/\ell} N^{1-1/\ell}$ via Hasse-derivative flat polynomials of order $\ell(F)$, proves failure of Zhao's bound for **all** $p \mid k$ via Frobenius (`F = X^{p^e} + C` attaining the exact maximum $q^{\kappa - (\lfloor N_0/u\rfloor - \kappa)}$), and matches quadratic upper & lower bounds ($D_F = Q^{o(1)}(Q^3 + N + Q^2\sqrt{N})$) in odd characteristic.

## Audit & Independent Verification Highlights

1. **Exact Finite-Field $\mathbb{F}_q[t]$ Ball-Cluster Measurements (`verify_fq_large_sieve.py`):**
   - Implemented exact quotient-ring polynomial arithmetic over $\mathbb{F}_q[t]$ (`gcd`, monic modular arithmetic, critical/subcritical $N_0$-ball binning of reduced fractions $a / F(n)$ without floats).
   - **B\'ezout Bounds (`Theorem main:bezout`, `thm:bezout` `(a)`–`(d)`):** Verified $\max_\alpha P_\kappa(\alpha)$ across all reduced fractions in every ball for $(q=3, X^2, \kappa=2,3)$, $(q=5, X^2, \kappa=2)$, $(q=5, X^3, \kappa=2)$, and $(q=3, (X-t)^2, \kappa=2)$ strictly satisfies all four piecewise regimes (`<= 1`, `<= k^kappa`, `<= k^{N_0-\beta-k\kappa} q^{\beta+(k+1)\kappa-N_0}`, `<= q^{\beta+(k+1)\kappa-N_0}`).
   - **Exact Frobenius Formula (`prop:frobexact`, `X^{p^e} + C`):** Verified $F = X^2 + t$ over $\mathbb{F}_2[t]$ ($\kappa=2,3$, all $N_0 \in [u\kappa, 2u\kappa]$) and $F = X^3 + t$ over $\mathbb{F}_3[t]$ ($\kappa=2$, $N_0 \in [6, 12]$) attain the **exact equality** $\max_\alpha P_\kappa(\alpha) = q^{\kappa - (\lfloor N_0/u \rfloor - \kappa)}$.
   - **Artin–Schreier Counterexample (`ex:artinSchreier`, $X^p - X$):** Verified $\ell(X^p - X) = 1$ ($F' = -1$) while reciprocal families $\{1/(n_0 + h)^p - (n_0 + h)\}$ produce exact clusters of $q^{\lceil(1-1/p)\kappa\rceil}$ pairs and $q^{\lceil(1-1/p)\kappa\rceil}/p$ distinct rational functions over $\mathbb{F}_2[t]$ and $\mathbb{F}_3[t]$.
   - **Quadratic Crossover (`Remark` lines 1582–1585):** Verified $q = 3 < 4$ gives quadratic bound $q^{7/2+\eps}$ sharper than $2^\kappa q^{3\kappa}$, whereas for all $q \ge 5$ odd, $2 < \sqrt{q}$ flips the advantage to B\'ezout.

## Verdict
- **CLEAN PASS.** All B\'ezout regimes, exact Frobenius cluster equalities, Artin–Schreier counterexample counts, mixed-power bounds, and geometric/exponent inequalities verify cleanly in zero-float pure-integer Python (`-W error`, `OVERALL: ALL PASS`) and zero-dependency Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
