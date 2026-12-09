# Sweep #24190 — Exclusive charged-pion production in neutrino scattering as a probe of gluon GTMDs (`arXiv:2612.10290`, Cycle #2624)

- **Date:** 2026-12-09
- **Paper:** *Exclusive charged-pion production in neutrino scattering as a probe of gluon GTMDs*, `arXiv:2612.10290` (`High Energy Physics Phenomenology, Neutrino Scattering & GTMDs (hep-ph)`)
- **Contribution:** [#21859 — `contributions/2026-12-09_neutrino_pion_bjorken_kinematics/NOTE.md`](../contributions/2026-12-09_neutrino_pion_bjorken_kinematics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24095` | **Verifier SHA-256:** `d47303e5d689ad67e6b816b326c1a881d602ef5b837100df0c1cebe78c28a8e2`
- **Verification:** **CLEAN PASS** — `python -W error verify_neutrino_pion_bjorken_kinematics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeutrinoPionBjorkenKinematics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bjorken W^2 >= M^2, inelasticity parity Q^2 = 2*(p.l)*x_B*y, and light-cone conservation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dis_threshold_w2_ge_m2, light_cone_prod_diff_sq, and four_momentum_conservation_q (ALL_ZERO_BAD)
