# Estimation of brain tissue oxygen tension using perfusion and susceptibility MRI: An oxygen transport framework (`arXiv:2612.10061`)

- **Cycle:** `#2712` | **Contrib:** `#22317` | **Sweep:** `#24723`
- **Opportunity ID:** `OPP-2026-12-09-24628`
- **Domain:** `Medical Physics & Biophysical Transport, Perfusion/Susceptibility MRI Oxygenation (physics.med-ph)`
- **Python Verifier (`-W error`):** [`verify_brain_oxygen_mri.py`](./verify_brain_oxygen_mri.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4bd1cbaa5ccb0a98b7b7dc14417c070d0f5555d8482a4a5fe84b6acacc9836bc`
- **Lean 4.36.0 Module:** [`lean/BrainOxygenTransportMRI.lean`](./lean/BrainOxygenTransportMRI.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coupled Fick-Krogh oxygen transport CMRO2 = F*Ca*E = Lc*(pc-pt) = Lt*pt, series conductance law, and monotone tissue p_t bounds.

- Verified 3 exact-Q suites over 27 series conductance laws 1/L_tot = 1/L_c + 1/L_t, 8 consistent Fick solvers, and 5 monotone sweeps
- Formalized 20 Init-only Lean 4.36.0 theorems including steady_state_pressure_balance, capillary_exceeds_tissue_oxygen, and series_conductance_less_lc (ALL_ZERO_BAD)
