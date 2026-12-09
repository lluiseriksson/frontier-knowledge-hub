# Generative Trajectory Forecasting and Relational Graph Reinforcement Learning for Scalable mmWave RIS Allocation (`arXiv:2612.10903`)

- **Cycle:** `#2362` | **Contrib:** `#20098` | **Sweep:** `#22149`
- **Opportunity ID:** `OPP-2026-12-09-22179`
- **Domain:** `mmWave Reconfigurable Intelligent Surface SNR & Trajectory Kinematics (cs.NI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ris_allocation_gain_snr.py`](./verify_ris_allocation_gain_snr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=728c90ed98596f2f712c60c37347f1e607c658b95091f500861283987495d9fb`
- **Lean 4.36.0 Module:** [`lean/RisAllocationGainSnr.lean`](./lean/RisAllocationGainSnr.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual-hop RIS cascaded gain positivity, additive direct+RIS power monotonicity, and kinematic displacement norm identity.

- Verified 3 exact-Q cascaded RIS gain aggregation, SNR coverage monotonicity, and kinematic step-norm certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including totalGain_ge_direct, rxPower_split, and covSlack_nonneg (ALL_ZERO_BAD)
