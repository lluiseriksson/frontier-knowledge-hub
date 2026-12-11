# Sweep #30929 — Three-dimensional hydrodynamical simulations of an eccentric main-sequence star merger: implications for blue straggler formation (`arXiv:2612.17161`, Cycle #3578)

- **Date:** 2026-12-11
- **Paper:** *Three-dimensional hydrodynamical simulations of an eccentric main-sequence star merger: implications for blue straggler formation*, `arXiv:2612.17161` (`Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#27693 — `contributions/2026-12-11_stellar_merger_blue_stragglers/NOTE.md`](../contributions/2026-12-11_stellar_merger_blue_stragglers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30389` | **Verifier SHA-256:** `beb5ae18edb4693674623d6c3e9c872a05a6bc7e9fc606a83f3a72368f622f4d`
- **Verification:** **CLEAN PASS** — `python -W error verify_stellar_merger_blue_stragglers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StellarMergerBlueStragglers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stellar-hydrodynamics suites confirming (1+e)/(1-e) = 7 eccentric ratio, L^2 = 2*I*E_rot, and dynamical vs spin-down mass-loss bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including rotational_energy_angular_mom_identity, dynamical_mass_loss_ratio_37_3000, and spindown_mass_loss_complement_84_permille (ALL_ZERO_BAD)
