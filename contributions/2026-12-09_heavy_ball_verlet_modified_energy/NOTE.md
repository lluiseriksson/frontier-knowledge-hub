# Heavy-ball acceleration beyond quadratics via Verlet energies (`arXiv:2612.10227`)

- **Cycle:** `#2647` | **Contrib:** `#21882` | **Sweep:** `#24213`
- **Opportunity ID:** `OPP-2026-12-09-24118`
- **Domain:** `Optimization and Control, Symplectic Verlet Momentum (math.OC)`
- **Python Verifier (`-W error`):** [`verify_heavy_ball_verlet_modified_energy.py`](./verify_heavy_ball_verlet_modified_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d26da5f7b8c79955afd156c056e26b34370531cd671f6a1685c50793bfdee36`
- **Lean 4.36.0 Module:** [`lean/HeavyBallVerletModifiedEnergy.lean`](./lean/HeavyBallVerletModifiedEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gradient inequality ||grad U||^2 <= 2*U for 1-smooth potentials, modified Verlet energy coercivity H_h >= (1 - h^2/4)*H, and exact harmonic conservation.

- Verified 3 exact-Q 1-smooth quadratic gradient bound, Verlet shadow energy coercivity over 0 <= h <= 2, and exact harmonic Velocity-Verlet invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including verlet_shadow_coercive_lower, verlet_shadow_nonneg_in_window, and stability_window_nonneg (ALL_ZERO_BAD)
