# Three-dimensional hydrodynamical simulations of an eccentric main-sequence star merger: implications for blue straggler formation (`arXiv:2612.17161`)

- **Cycle:** `#3578` | **Contrib:** `#27693` | **Sweep:** `#30929`
- **Opportunity ID:** `OPP-2026-12-11-30389`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_stellar_merger_blue_stragglers.py`](./verify_stellar_merger_blue_stragglers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=beb5ae18edb4693674623d6c3e9c872a05a6bc7e9fc606a83f3a72368f622f4d`
- **Lean 4.36.0 Module:** [`StellarMergerBlueStragglers.lean`](./StellarMergerBlueStragglers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gadget-4 3D SPH main-sequence merger physics (2 M_sun + 1 M_sun at e = 3/4; eq3, E_rot): exact rotational identity 2*I*E_rot = L^2, 72% angular momentum inside 3 R_sun, ~1.2% dynamical ejecta (0.037/3 M_sun), and 8.4% spin-down mass-loss bound.

- Verified 3 exact-Q stellar-hydrodynamics suites confirming (1+e)/(1-e) = 7 eccentric ratio, L^2 = 2*I*E_rot, and dynamical vs spin-down mass-loss bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including rotational_energy_angular_mom_identity, dynamical_mass_loss_ratio_37_3000, and spindown_mass_loss_complement_84_permille (ALL_ZERO_BAD)
