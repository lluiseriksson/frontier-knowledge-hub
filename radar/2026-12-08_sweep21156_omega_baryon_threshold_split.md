# Sweep #21156 — Status and developments in Ω baryon spectroscopy (`arXiv:2612.11184`, Cycle #2259)

- **Date:** 2026-12-08
- **Paper:** *Status and developments in Ω baryon spectroscopy*, `arXiv:2612.11184` (`Strange Baryon Spectroscopy & Strong-Decay Kinematics (hep-ph, hep-ex)`)
- **Contribution:** [#19195 — `contributions/2026-12-08_omega_baryon_threshold_split/NOTE.md`](../contributions/2026-12-08_omega_baryon_threshold_split/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21186` | **Verifier SHA-256:** `3d4404f5b97cf4e5a0fbb5822d845aa25c8ed0bd12652c50f84bb91507138da1`
- **Verification:** **CLEAN PASS** — `python -W error verify_omega_baryon_threshold_split.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OmegaBaryonThresholdSplit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Omega baryon ground/excited states confirming Omega(2012) < m(Xi*)+m(K) < Omega(2250) threshold ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including decayQ_channel_gap, reggeM2_gap, and decayQ_res2012_xistark_sample (ALL_ZERO_BAD)
