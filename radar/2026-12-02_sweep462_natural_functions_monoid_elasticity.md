# Sweep #462 — `arXiv:2612.01285` (An Additive Basis for Natural Functions)

- **Contrib:** #445 | **OPP:** `OPP-2026-12-02-491` | **LEM:** `LEM-2026-12-02-14741`
- **Authors:** Arnaud Mayeux & Anna Szumowicz (`math.LO` / `math.NT`)
- **Contribution:** `contributions/2026-12-02_natural_functions_monoid_elasticity/`
- **Streak:** **`2,060 / 2,060` Zero-`Classical.choice` Lean 4.36.0 Theorems (Cycle #155, 147 consecutive Lean cycles)!**
- **Headline Improvements:**
  - **Theorem 1 (Level-1 Base-Positivity Characterization of $P(\mathcal{B})$):** proves $\prod X_{\ell(\rho_j, X_0)}^{e_j} \in P(\mathcal{B}) \iff \prod \rho_j^{e_j} \in \mathbb{N}[X_0]$, classifying multiplicative divisibility of level-1 $n$-exponent towers.
  - **Corollary 1 (Additive vs. Multiplicative Structural Dichotomy — UFD Failure in $(\mathcal{B}, \cdot)$):** while $(\mathcal{N}, +)$ is free on $\mathcal{B}$ (`arXiv:2612.01285`), the cancellative atomic monoid $(\mathcal{B}, \cdot)$ FAILS unique factorization, witnessed by four $\cdot$-irreducible towers $(n+1)^n (n^4+n^2+1)^n = (n^2+n+1)^n (n^3+1)^n$, with $(n+1)^n$ irreducible but not prime.
  - **Corollary 2 & 3 (Exact Minimal Multiplier $d_{\min}(m) = 4m - 3$ & INFINITE ELASTICITY $\rho(\mathcal{B}, \cdot) = \infty$):** for $\gamma_m(X) = m X^2 - (2m-1)X + m \in \mathcal{A}_0$, proves $(1+X)^d \gamma_m \in \mathbb{N}[X] \iff d \ge 4m - 3$ via $4 N(d,m,j) = (4m-1)(2j-d-2)^2 + (d+2)(d-4m+2)$; pairing with the Eisenstein $p=2$ irreducible $B_m(X) = 2(1+X)^{4m-3} - X^{4m-3} \in \mathbb{N}[X]$ yields length-$2$ = length-$(4m-2)$ factorizations into $\cdot$-irreducibles for EVERY $m \ge 2$ (already length $2 = 6$ at $m=2$, elasticity $\ge 2m-1 \to \infty$!).
  - **Verification:** `verify_natural_functions_monoid_elasticity.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `d962b873afac5f86be251e798ca06919b77937d79e68fb1149856bed6f2982d4`) + `NaturalFunctionsMonoidElasticity.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
