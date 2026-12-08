# Sweep #18167 — Exceptional Hermite Killing & QSDs (`arXiv:2612.07276`, Cycle #1495)

- **Date:** 2026-12-08
- **Paper:** *Optimal Killing and Quasi-Stationarity for Exceptional Hermite Diffusions*, `arXiv:2612.07276` (`Stochastic Diffusions / Orthogonal Polynomials (math.PR, math.CA)`)
- **Contribution:** [#16995 — `contributions/2026-12-08_exceptional_hermite_killing_qsd/NOTE.md`](../contributions/2026-12-08_exceptional_hermite_killing_qsd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18197` | **Lemma ID:** `LEM-2026-12-08-333316854`
- **Verification:** **CLEAN PASS** — python -W error verify_exceptional_hermite_killing_qsd.py -> CHECKS=78/78, OVERALL: ALL PASS; lean -DwarningAsError=true ExceptionalHermiteKillingQsd.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0b7ff433e785ae073007a44690ab7fce4556ba007bfe1c107a939628f7f6c6f1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Square-root-free Christoffel-Darboux trace K_l(x,x) and Jacobi squared Rayleigh quotient h_{0,l}(x) matching closed-form rational extensions F={1,2},{2,3},{4,5}
Exact global minimum and maximum extrema 4*l - 8*xi_{l+1}^2 <= h_{0,l}(x) <= 4*l - 8*eta_{l+1}^2 and ell=1 identically zero theorem
Complete classification of infinite QSD absorption spectrum (-m_l, alpha_l] of width 4*(l-1) with unique symmetric distribution at theta = 1/2
