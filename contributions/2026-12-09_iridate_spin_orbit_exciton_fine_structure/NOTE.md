# Crystal-controlled fine structure of spin-orbit excitons in LiIrF6 and CsIrF6 (`arXiv:2612.09994`)

- **Cycle:** `#2734` | **Contrib:** `#22754` | **Sweep:** `#25190`
- **Opportunity ID:** `OPP-2026-12-09-25095`
- **Domain:** `Condensed Matter & Materials Science, Iridate Spin-Orbit Excitons (cond-mat.str-el, cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_iridate_spin_orbit.py`](./verify_iridate_spin_orbit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=853faf32e4b14345f5d6e09251588cff330525c3d5fb3ed1f4f3175ba0afb52c`
- **Lean 4.36.0 Module:** [`lean/IridateSpinOrbitExciton.lean`](./lean/IridateSpinOrbitExciton.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies J=1 spin-orbit trace invariance Tr(H) = 3*Delta_1, trigonal centroid reconstruction, and exact 3-player Shapley efficiency ([71/6, 46/3, 53/6]).

- Verified 3 exact-Q suites over J=1 crystal-field traces, exact Shapley attributions summing to 36, and weak-field limits delta_TA = D/2
- Formalized 20 Init-only Lean 4.36.0 theorems including hEff_trigonal_traceless, shapley3_efficiency, and trigonal_energy_reconstruction (ALL_ZERO_BAD)
