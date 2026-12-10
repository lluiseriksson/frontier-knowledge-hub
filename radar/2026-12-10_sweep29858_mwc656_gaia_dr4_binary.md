# Sweep #29858 — The environment and nature of MWC 656 in Gaia DR4 (`arXiv:2612.15447`, Cycle #3397)

- **Date:** 2026-12-10
- **Paper:** *The environment and nature of MWC 656 in Gaia DR4*, `arXiv:2612.15447` (`High Energy Astrophysical Phenomena (astro-ph.HE); Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#26767 — `contributions/2026-12-10_mwc656_gaia_dr4_binary/NOTE.md`](../contributions/2026-12-10_mwc656_gaia_dr4_binary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29763` | **Verifier SHA-256:** `7bdba3aa30b00d314bd304dd6a6d0ac5b53e4c1bcb6f51d2e11bc934fd771fdb`
- **Verification:** **CLEAN PASS** — `python -W error verify_mwc656_gaia_dr4_binary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Mwc656GaiaDr4Binary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaia DR4 astrometry suites confirming 0.120 > 0.061 mas BH exclusion, escape-velocity radial binding margin, and < 9e-5 chance-alignment statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including black_hole_photocenter_ruled_out, binding_velocity_gap, and chance_alignment_prob_tiny (ALL_ZERO_BAD)
