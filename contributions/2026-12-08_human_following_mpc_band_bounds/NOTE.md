# Memory-Augmented MPC for Human-Following robot in Cluttered Environments (`arXiv:2612.11313`)

- **Cycle:** `#2187` | **Contrib:** `#18853` | **Sweep:** `#20639`
- **Opportunity ID:** `OPP-2026-12-08-20669`
- **Domain:** `Human-Following MPC & Pinhole Depth Tracking (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_human_following_mpc_band_bounds.py`](./verify_human_following_mpc_band_bounds.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=fe48e3f728c21e3d1991fa3d194e8ae5b8df07a62ea40d1a9cedfcf2785ef286`
- **Lean 4.36.0 Module:** [`lean/HumanFollowingMpcBandBounds.lean`](./lean/HumanFollowingMpcBandBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies human-robot tracking safety band width d_max - d_min = d_s >= 0 and pinhole depth backprojection consistency.

- Verified 2 exact-Q RGB-D pinhole camera projections, discounted horizon MPC costs, and safety corridor widths
- Formalized 20 Init-only Lean 4.36.0 theorems including corr_width_eq_ds, pinholeNum_shift, and corrMax_ge_min (ALL_ZERO_BAD)
