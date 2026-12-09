# Balanced photothermal infrared spectroscopy with thermoresistive silicon nitride membranes (`arXiv:2612.10901`)

- **Cycle:** `#2363` | **Contrib:** `#20099` | **Sweep:** `#22150`
- **Opportunity ID:** `OPP-2026-12-09-22180`
- **Domain:** `Thermoresistive Photothermal IR Membranes & Wheatstone Bridge Response (physics.ins-det)`
- **Python Verifier (`-W error`):** [`verify_thermoresistive_divider_bound.py`](./verify_thermoresistive_divider_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f62ab12a0c6155dce49cd0fe96f44a4de8a5ad1f9e9ea53854452923b0a0f0fd`
- **Lean 4.36.0 Module:** [`lean/ThermoresistiveDividerBound.lean`](./lean/ThermoresistiveDividerBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies thermal divider attenuation dT_el <= P_a * min(R_loss, R_frame), Wheatstone bridge odd linearity, and fourth-power radiation monotonicity.

- Verified 3 exact-Q thermal divider attenuation, Wheatstone bridge differential response, and radiative linearization gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including thNum_le_loss_scaled, bridgeNum_pair_cancel, and radDiff_nonneg (ALL_ZERO_BAD)
