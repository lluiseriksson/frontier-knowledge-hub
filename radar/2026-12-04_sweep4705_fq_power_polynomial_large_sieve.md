# Sweep #4705 — The Large Sieve with Power and Polynomial Moduli over `F_q[t]` (`arXiv:2612.04734`, Cycle #331)

- **Date:** 2026-12-04
- **Authors & Paper:** Nilanjan Bag, Stephan Baier, Sagnik Chakraborty & Sean B. Lynch, *The large sieve with power and polynomial moduli over $\mathbb{F}_q[t]$: B\'ezout's theorem and ramification*, `arXiv:2612.04734` (`math.NT`)
- **Contribution:** [#4603 — `contributions/2026-12-04_fq_power_polynomial_large_sieve/NOTE.md`](../contributions/2026-12-04_fq_power_polynomial_large_sieve/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4730` | **Lemma ID:** `LEM-2026-12-04-333315691`
- **Verification:** **CLEAN PASS** — pure-integer exact `F_q[t]` polynomial-quotient verifier `OVERALL: ALL PASS` (SHA-256 `2800624b0972c801c74686753cfadb00728a58745bbfac93d4dd4e15360ba49b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **B'ezout Ball-Cluster Bounds over `F_q[t]` (`Thm main:bezout`, `thm:bezout(a)-(d)`, `T1`–`T4`):** Measured exact `max_alpha P_kappa(alpha)` across all reduced fractions `a/n^k` and `(X-t)^2` for `(q=3, k=2, kappa=2,3)`, `(q=5, k=2,3, kappa=2)`, and `(q=3, k=4, kappa=2)` in zero-float `F_q[t]` arithmetic; every ball obeys all 4 B'ezout regimes (`<=1`, `<=k^kappa`, interpolation, trivial) and Lean proved exact geometric-series constant `(k^{Q0+1}-1)/(k-1) < k/(k-1)*k^{Q0}`.
2. **Exact Frobenius Clusters & Artin–Schreier Counterexample (`prop:frobeniusInfinity`, `prop:frobexact`, `ex:artinSchreier`, `T7`–`T14`):** Verified `F = X^{p^e} + t` hits exact equality `max P_kappa = q^{kappa - (floor(N0/u) - kappa)}` over `F_2[t]` and `F_3[t]`, `X^p - X` hits `q^{ceil((1-1/p)kappa)}` pairs despite `ell=1`, and proved universal Freshman's Dream laws `(a+b)^2 = a^2+b^2 (mod 2)` (`T12`) and `(a+b)^3 = a^3+b^3 (mod 3)` (`T13`).
3. **Flat Ramification Order `ell(F)` & Quadratic Crossover (`main:lower`, `main:quad`, `T5`–`T6`, `T15`–`T20`):** Verified critical lower exponent `1 + k/ell + (k+1)(1 - 1/ell)`, square-root congruence class bound `2^{omega(s)}`, and exact `q=3` vs `q>=5` crossover (`3 < 4` vs `4 < q`).
