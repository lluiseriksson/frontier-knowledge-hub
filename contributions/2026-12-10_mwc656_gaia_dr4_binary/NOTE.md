# The environment and nature of MWC 656 in Gaia DR4 (`arXiv:2612.15447`)

- **Cycle:** `#3397` | **Contrib:** `#26767` | **Sweep:** `#29858`
- **Opportunity ID:** `OPP-2026-12-10-29763`
- **Domain:** `High Energy Astrophysical Phenomena (astro-ph.HE); Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_mwc656_gaia_dr4_binary.py`](./verify_mwc656_gaia_dr4_binary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7bdba3aa30b00d314bd304dd6a6d0ac5b53e4c1bcb6f51d2e11bc934fd771fdb`
- **Lean 4.36.0 Module:** [`Mwc656GaiaDr4Binary.lean`](./Mwc656GaiaDr4Binary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaia DR4 photocenter orbit upper limit 0.061 mas ruling out 0.120 mas BH model in favor of stripped companion (eq:axis), gravitational binding threshold |Delta v_r|^2 < v_esc^2 - v_trans^2 (eq:escape), and astrometric chance-alignment probabilities (2/1002 & 9e-5).

- Verified 3 exact-Q Gaia DR4 astrometry suites confirming 0.120 > 0.061 mas BH exclusion, escape-velocity radial binding margin, and < 9e-5 chance-alignment statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including black_hole_photocenter_ruled_out, binding_velocity_gap, and chance_alignment_prob_tiny (ALL_ZERO_BAD)
