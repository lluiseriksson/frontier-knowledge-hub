# Sweep #24213 — Heavy-ball acceleration beyond quadratics via Verlet energies (`arXiv:2612.10227`, Cycle #2647)

- **Date:** 2026-12-09
- **Paper:** *Heavy-ball acceleration beyond quadratics via Verlet energies*, `arXiv:2612.10227` (`Optimization and Control, Symplectic Verlet Momentum (math.OC)`)
- **Contribution:** [#21882 — `contributions/2026-12-09_heavy_ball_verlet_modified_energy/NOTE.md`](../contributions/2026-12-09_heavy_ball_verlet_modified_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24118` | **Verifier SHA-256:** `0d26da5f7b8c79955afd156c056e26b34370531cd671f6a1685c50793bfdee36`
- **Verification:** **CLEAN PASS** — `python -W error verify_heavy_ball_verlet_modified_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeavyBallVerletModifiedEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 1-smooth quadratic gradient bound, Verlet shadow energy coercivity over 0 <= h <= 2, and exact harmonic Velocity-Verlet invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including verlet_shadow_coercive_lower, verlet_shadow_nonneg_in_window, and stability_window_nonneg (ALL_ZERO_BAD)
