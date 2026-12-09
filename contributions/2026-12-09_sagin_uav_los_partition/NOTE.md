# Performance Analysis of Space-Air-Ground Integrated MEC Networks (`arXiv:2612.10973`)

- **Cycle:** `#2339` | **Contrib:** `#20075` | **Sweep:** `#22126`
- **Opportunity ID:** `OPP-2026-12-09-22156`
- **Domain:** `Space-Air-Ground Integrated MEC Networks (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_sagin_uav_los_partition.py`](./verify_sagin_uav_los_partition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c8f86369b872dd4c515beb9c460036997e5135f318d33db4693851e8814f483`
- **Lean 4.36.0 Module:** [`lean/SaginUavLosPartition.lean`](./lean/SaginUavLosPartition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies UAV LoS/NLoS probability partition P_L + P_N = 1 and convex downlink gain enclosure rn <= avg_gain <= rl.

- Verified 3 exact-Q SAGIN UAV LoS/NLoS partitions confirming exact convex combination bounds and excess sensitivity
- Formalized 20 Init-only Lean 4.36.0 theorems including mixGain_between, mixGain_excess, and mixGain_deficit (ALL_ZERO_BAD)
