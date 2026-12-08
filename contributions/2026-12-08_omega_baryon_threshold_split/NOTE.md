# Status and developments in Ω baryon spectroscopy (`arXiv:2612.11184`)

- **Cycle:** `#2259` | **Contrib:** `#19195` | **Sweep:** `#21156`
- **Opportunity ID:** `OPP-2026-12-08-21186`
- **Domain:** `Strange Baryon Spectroscopy & Strong-Decay Kinematics (hep-ph, hep-ex)`
- **Python Verifier (`-W error`):** [`verify_omega_baryon_threshold_split.py`](./verify_omega_baryon_threshold_split.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3d4404f5b97cf4e5a0fbb5822d845aa25c8ed0bd12652c50f84bb91507138da1`
- **Lean 4.36.0 Module:** [`lean/OmegaBaryonThresholdSplit.lean`](./lean/OmegaBaryonThresholdSplit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Omega* strong-decay Q-value splitting between Xi Kbar and Xi(1530) Kbar explaining sub-threshold Omega(2012) suppression vs open Omega(2250).

- Verified 3 exact-Q Omega baryon ground/excited states confirming Omega(2012) < m(Xi*)+m(K) < Omega(2250) threshold ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including decayQ_channel_gap, reggeM2_gap, and decayQ_res2012_xistark_sample (ALL_ZERO_BAD)
