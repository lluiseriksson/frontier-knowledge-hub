# Localization transitions from closed-loop sensing of active agents (`arXiv:2612.09612`)

- **Cycle:** `#2884` | **Contrib:** `#23649` | **Sweep:** `#26230`
- **Opportunity ID:** `OPP-2026-12-10-26135`
- **Domain:** `Non-Equilibrium Statistical Mechanics, Active Sensing Transitions (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_active_sensing_localization.py`](./verify_active_sensing_localization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=940891cf84eb42de9bde227844ecf4e6617ff066aa1b049e0b138214da2d7dde`
- **Lean 4.36.0 Module:** [`ActiveSensingLocalization.lean`](./ActiveSensingLocalization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies radial Stratonovich Fokker-Planck power-law stationary profile alpha = (d+1) + 1/(mu*kappa*B*(1-q)) = 17/3, relaxation rate lambda_2, and localization threshold q_*^{(2)} = 1 - 1/(mu*kappa*B).

- Verified 3 exact-Q suites covering d/dr log rho_0 == A_r(r)/D_r(r) identically, critical lambda_2 sign flip at q_*^{(2)}=1/3, and stationary variance 25/2
- Formalized 20 Init-only Lean 4.36.0 theorems including lambda2_pos_iff_q_above_threshold, radial_diffusion_strict_pos, and normalizability_always_exceeds_dim (ALL_ZERO_BAD)
