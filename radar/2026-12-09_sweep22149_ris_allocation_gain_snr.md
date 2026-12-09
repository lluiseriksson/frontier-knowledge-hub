# Sweep #22149 — Generative Trajectory Forecasting and Relational Graph Reinforcement Learning for Scalable mmWave RIS Allocation (`arXiv:2612.10903`, Cycle #2362)

- **Date:** 2026-12-09
- **Paper:** *Generative Trajectory Forecasting and Relational Graph Reinforcement Learning for Scalable mmWave RIS Allocation*, `arXiv:2612.10903` (`mmWave Reconfigurable Intelligent Surface SNR & Trajectory Kinematics (cs.NI, cs.LG)`)
- **Contribution:** [#20098 — `contributions/2026-12-09_ris_allocation_gain_snr/NOTE.md`](../contributions/2026-12-09_ris_allocation_gain_snr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22179` | **Verifier SHA-256:** `728c90ed98596f2f712c60c37347f1e607c658b95091f500861283987495d9fb`
- **Verification:** **CLEAN PASS** — `python -W error verify_ris_allocation_gain_snr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RisAllocationGainSnr.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cascaded RIS gain aggregation, SNR coverage monotonicity, and kinematic step-norm certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including totalGain_ge_direct, rxPower_split, and covSlack_nonneg (ALL_ZERO_BAD)
