# Sweep #20639 — Memory-Augmented MPC for Human-Following robot in Cluttered Environments (`arXiv:2612.11313`, Cycle #2187)

- **Date:** 2026-12-08
- **Paper:** *Memory-Augmented MPC for Human-Following robot in Cluttered Environments*, `arXiv:2612.11313` (`Human-Following MPC & Pinhole Depth Tracking (cs.RO)`)
- **Contribution:** [#18853 — `contributions/2026-12-08_human_following_mpc_band_bounds/NOTE.md`](../contributions/2026-12-08_human_following_mpc_band_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20669` | **Verifier SHA-256:** `fe48e3f728c21e3d1991fa3d194e8ae5b8df07a62ea40d1a9cedfcf2785ef286`
- **Verification:** **CLEAN PASS** — `python -W error verify_human_following_mpc_band_bounds.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HumanFollowingMpcBandBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q RGB-D pinhole camera projections, discounted horizon MPC costs, and safety corridor widths
- Formalized 20 Init-only Lean 4.36.0 theorems including corr_width_eq_ds, pinholeNum_shift, and corrMax_ge_min (ALL_ZERO_BAD)
