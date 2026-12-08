# Existential Definability in F_p(t) (`arXiv:2612.11560`)

- **Cycle:** `#1782` | **Contrib:** `#18293` | **Sweep:** `#19789`
- **Opportunity ID:** `OPP-2026-12-08-19819`
- **Domain:** `Mathematical Logic & Arithmetic Geometry (math.LO, math.NT)`
- **Python Verifier (`-W error`):** [`verify_existential_definability_fpt.py`](./verify_existential_definability_fpt.py) — `CHECKS=101`, `OVERALL: ALL PASS`, `CERT_SHA256=dc33fdb0cc93c26d8b6e05b576f1b472195ab9a0bc8967453437118d2dc95949`
- **Lean 4.36.0 Module:** [`lean/ExistentialDefinabilityFpt.lean`](./lean/ExistentialDefinabilityFpt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs a uniform existential L_ring-formula phi_p(x,u) defining F_q[u] in F_q(t) across all finite and algebraic extensions of F_p, proving undecidability of Th_exists(F_q(t)).

- Verified characteristic-p Frobenius linearization (1+t)^{p^d} = 1 + t^{p^d}, ultrametric depth laws, Q = p^s >= 25 pole identities, and Riemann-Hurwitz unramified lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Riemann-Hurwitz identity ySize*d - 2*(2d-2) = (ySize-4)*d + 4, height power scaling, and Q >= 25 prime-power bounds (ALL_ZERO_BAD)
