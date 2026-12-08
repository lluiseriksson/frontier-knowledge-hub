# Sweep #18211 — Lower Bound for Isogenous Reduction Primes (`arXiv:2612.09208`, Cycle #1539)

- **Date:** 2026-12-08
- **Paper:** *Lower bound for primes of isogenous reduction of elliptic curves*, `arXiv:2612.09208` (`Number Theory & Arithmetic Geometry / Elliptic Curves & Heights (math.NT, math.AG)`)
- **Contribution:** [#17039 — `contributions/2026-12-08_isogenous_reduction_elliptic_lower/NOTE.md`](../contributions/2026-12-08_isogenous_reduction_elliptic_lower/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18241` | **Lemma ID:** `LEM-2026-12-08-333316898`
- **Verification:** **CLEAN PASS** — python -W error verify_isogenous_reduction_elliptic_lower.py -> CHECKS=229/229, OVERALL: ALL PASS; lean -DwarningAsError=true IsogenousReductionEllipticLower.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c39a195fc33de5c5e6c0541e60a876d4e51bcf6619fcdb17ae3d5feed39a4201`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact integer verification of multiplicative Hecke translate count e_N = N*prod_{p|N}(1 + 1/p) through N = 50 and e_{p^2} = p*(p + 1)
Exact Neron-Severi & Shioda Kummer Picard rank jump rho(Kum(E x E')) = 18 generically vs > 18 at primes in S_{E,E'}
Explicit F_p Frobenius trace enumeration for 5 <= p <= 97 on (y^2=x^3-x, y^2=x^3+x+1) obeying Hasse bound and locating explicit isogenous primes
