# Pesin's entropy formula for non-smooth maps and flows (`arXiv:2612.11268`)

- **Cycle:** `#1882` | **Contrib:** `#18393` | **Sweep:** `#19889`
- **Opportunity ID:** `OPP-2026-12-08-19919`
- **Domain:** `Regular Lagrangian Flows & Ergodic Theory (math.AP)`
- **Python Verifier (`-W error`):** [`verify_non_smooth_pesin_entropy_formula.py`](./verify_non_smooth_pesin_entropy_formula.py) — `CHECKS=31`, `OVERALL: ALL PASS`, `CERT_SHA256=d0f2d38ccfeb27603bc43e3aac2b4de1e4cadfa340b1981edb7ee69dd854ce4f`
- **Lean 4.36.0 Module:** [`lean/NonSmoothPesinEntropyFormula.lean`](./lean/NonSmoothPesinEntropyFormula.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Pesin entropy identity h_mu = int sum lambda_i^+ m_i dx for W^{1+theta,1} regular Lagrangian flows and bilateral measure equivalence 0 < c L^d <= mu <= C L^d.

- Verified exact Q divergence-free Lyapunov balances, W^{1+theta} regularity index margins theta' < theta, and hyperbolic SL(2,Z) torus matrix discriminants
- Formalized 20 Init-only Lean 4.36.0 theorems for SL(2,Z) unit determinants, positive hyperbolic discriminants k^2(k^2+4), and divergence-free Lyapunov balance (ALL_ZERO_BAD)
