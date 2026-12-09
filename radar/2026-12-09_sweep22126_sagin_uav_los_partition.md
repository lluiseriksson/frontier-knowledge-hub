# Sweep #22126 — Performance Analysis of Space-Air-Ground Integrated MEC Networks (`arXiv:2612.10973`, Cycle #2339)

- **Date:** 2026-12-09
- **Paper:** *Performance Analysis of Space-Air-Ground Integrated MEC Networks*, `arXiv:2612.10973` (`Space-Air-Ground Integrated MEC Networks (eess.SY)`)
- **Contribution:** [#20075 — `contributions/2026-12-09_sagin_uav_los_partition/NOTE.md`](../contributions/2026-12-09_sagin_uav_los_partition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22156` | **Verifier SHA-256:** `9c8f86369b872dd4c515beb9c460036997e5135f318d33db4693851e8814f483`
- **Verification:** **CLEAN PASS** — `python -W error verify_sagin_uav_los_partition.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SaginUavLosPartition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SAGIN UAV LoS/NLoS partitions confirming exact convex combination bounds and excess sensitivity
- Formalized 20 Init-only Lean 4.36.0 theorems including mixGain_between, mixGain_excess, and mixGain_deficit (ALL_ZERO_BAD)
