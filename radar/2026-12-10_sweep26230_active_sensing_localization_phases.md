# Sweep #26230 — Localization transitions from closed-loop sensing of active agents (`arXiv:2612.09612`, Cycle #2884)

- **Date:** 2026-12-10
- **Paper:** *Localization transitions from closed-loop sensing of active agents*, `arXiv:2612.09612` (`Non-Equilibrium Statistical Mechanics, Active Sensing Transitions (cond-mat.stat-mech)`)
- **Contribution:** [#23649 — `contributions/2026-12-10_active_sensing_localization_phases/NOTE.md`](../contributions/2026-12-10_active_sensing_localization_phases/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26135` | **Verifier SHA-256:** `940891cf84eb42de9bde227844ecf4e6617ff066aa1b049e0b138214da2d7dde`
- **Verification:** **CLEAN PASS** — `python -W error verify_active_sensing_localization.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ActiveSensingLocalization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering d/dr log rho_0 == A_r(r)/D_r(r) identically, critical lambda_2 sign flip at q_*^{(2)}=1/3, and stationary variance 25/2
- Formalized 20 Init-only Lean 4.36.0 theorems including lambda2_pos_iff_q_above_threshold, radial_diffusion_strict_pos, and normalizability_always_exceeds_dim (ALL_ZERO_BAD)
