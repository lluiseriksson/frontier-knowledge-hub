# On empirical-measure large deviations for piecewise deterministic Markov processes (`arXiv:2612.11541`)

- **Cycle:** `#1990` | **Contrib:** `#18501` | **Sweep:** `#19997`
- **Opportunity ID:** `OPP-2026-12-08-20027`
- **Domain:** `Probability Theory & Piecewise Deterministic Markov Processes (math.PR)`
- **Python Verifier (`-W error`):** [`verify_pdmp_zigzag_ldp_entropy.py`](./verify_pdmp_zigzag_ldp_entropy.py) — `CHECKS=21`, `OVERALL: ALL PASS`, `CERT_SHA256=79039a9cc06d78a759938e264ce6ffa3ecb9fca085f4c855d5065f4982aaf35a`
- **Lean 4.36.0 Module:** [`lean/PdmpZigzagLdpEntropy.lean`](./lean/PdmpZigzagLdpEntropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Poisson Donsker-Varadhan rate scaling l(a,b) = b*l(a/b,1) >= 0, Legendre conjugacy, and zig-zag finite-rate velocity symmetry eta+ = eta-.

- Verified 21 exact-Q Poisson relative entropy Taylor/Legendre lower bounds and zig-zag Fokker-Planck flux symmetry rho' = -(phi+ - phi-) rho
- Formalized 20 Init-only Lean 4.36.0 theorems including legendreRateObj_linear_lower, velAsymmetry_balanced, and zigzag_positive_density_balance (ALL_ZERO_BAD)
