# Exclusive charged-pion production in neutrino scattering as a probe of gluon GTMDs (`arXiv:2612.10290`)

- **Cycle:** `#2624` | **Contrib:** `#21859` | **Sweep:** `#24190`
- **Opportunity ID:** `OPP-2026-12-09-24095`
- **Domain:** `High Energy Physics Phenomenology, Neutrino Scattering & GTMDs (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_neutrino_pion_bjorken_kinematics.py`](./verify_neutrino_pion_bjorken_kinematics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d47303e5d689ad67e6b816b326c1a881d602ef5b837100df0c1cebe78c28a8e2`
- **Lean 4.36.0 Module:** [`lean/NeutrinoPionBjorkenKinematics.lean`](./lean/NeutrinoPionBjorkenKinematics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies neutrino DIS invariant mass identity W^2 = M^2 + Q^2*(1/x_B - 1), light-cone relation 2*v^+*v^- - |v_perp|^2 = v0^2 - v3^2 - |v_perp|^2, and Q^2 = 2*(p.l)*x_B*y.

- Verified 3 exact-Q Bjorken W^2 >= M^2, inelasticity parity Q^2 = 2*(p.l)*x_B*y, and light-cone conservation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dis_threshold_w2_ge_m2, light_cone_prod_diff_sq, and four_momentum_conservation_q (ALL_ZERO_BAD)
