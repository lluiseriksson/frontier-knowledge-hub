# Anderson-Weber Is Not Asymptotically Optimal for Symmetric Rendezvous on Complete Graphs (`arXiv:2612.11388`)

- **Cycle:** `#1841` | **Contrib:** `#18352` | **Sweep:** `#19848`
- **Opportunity ID:** `OPP-2026-12-08-19878`
- **Domain:** `Stochastic Operations Research & Graph Games (math.OC)`
- **Python Verifier (`-W error`):** [`verify_anderson_weber_symmetric_rendezvous.py`](./verify_anderson_weber_symmetric_rendezvous.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=e7438b92ab561b21f7388b7970f9071ce9930e0a9d5a3c9976b9fa245955462c`
- **Lean 4.36.0 Module:** [`lean/AndersonWeberSymmetricRendezvous.lean`](./lean/AndersonWeberSymmetricRendezvous.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Refutes Anderson-Weber asymptotic optimality via rational lower certificate M_n/n >= L_inf = 0.8115435... and mixed-test complement product inequalities.

- Verified exact Q Taylor-bracketed complement-product lower bounds prod(1-p_i) - (1-z) >= (z-s) C(z), coincidence C(1) = K(1) = e^{-1}, and certificate > 0.81
- Formalized 20 Init-only Lean 4.36.0 theorems for Anderson-Weber gap separation, mixed-product monotonicity, and complement-product bounds (ALL_ZERO_BAD)
