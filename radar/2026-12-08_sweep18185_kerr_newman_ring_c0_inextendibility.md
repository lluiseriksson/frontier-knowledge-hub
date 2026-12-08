# Sweep #18185 — Charged Kerr-Newman C^0-Inextendibility (`arXiv:2612.08523`, Cycle #1513)

- **Date:** 2026-12-08
- **Paper:** *Global C^0-inextendibility of charged Kerr-Newman deformations*, `arXiv:2612.08523` (`Lorentzian Geometry / General Relativity (gr-qc, math.DG)`)
- **Contribution:** [#17013 — `contributions/2026-12-08_kerr_newman_ring_c0_inextendibility/NOTE.md`](../contributions/2026-12-08_kerr_newman_ring_c0_inextendibility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18215` | **Lemma ID:** `LEM-2026-12-08-333316872`
- **Verification:** **CLEAN PASS** — python -W error verify_kerr_newman_ring_c0_inextendibility.py -> CHECKS=1080/1080, OVERALL: ALL PASS; lean -DwarningAsError=true KerrNewmanRingC0Inextendibility.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b3f027c012d53804f88a1996d1504bc93fbf24ab35f11ceae3f480f19e8351c1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact charged Carter ring limits: A(0) = a^2 + q^2, -Sigma*g(X,X) -> a^2*q^2/Xi_C^2, -Sigma*g(T,T) -> q^2, and orbital (T,X) determinant -A*B*sin^2(theta)/Xi_C^2
Exact helical Killing norm cancellation Sigma*g(Z,Z) -> -(a^2+q^2)(1-a*Omega)^2 + a^2(1-a*Omega)^2 = -q^2(1-a*Omega)^2 < 0 throughout admissible Omega
Mixed-class stationary timelike collar estimate k(T,T) <= -q^2/(4*Sigma) from C*sigma^2 <= q^2/4 and Osgood two-clock divergence bounds
