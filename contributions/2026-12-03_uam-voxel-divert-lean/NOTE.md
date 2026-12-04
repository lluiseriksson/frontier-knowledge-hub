# Voxel Occupancy Thresholds and Local Diversion Control for Congestion Mitigation in Free-Flight Urban Air Mobility: Constructive Lean 4 Universal airspace congestion-mitigation invariant proving diverting exact threshold excess `occ - cap` whenever `cap <= occ` restores safe voxel occupancy `occ - (occ - cap) = cap` while conserving aircraft count

- **Original Paper:** Chungi Min, Seunghwan Heo, Kyowon Song, [arXiv:2612.00950](https://arxiv.org/abs/2612.00950)
- **Date (UTC):** 2026-12-04T07:17:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d04de82a494c56c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uam_voxel_divert.py`](src/verify_uam_voxel_divert.py), [`lean/UamVoxelDivert.lean`](lean/UamVoxelDivert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chungi Min, Seunghwan Heo, Kyowon Song ([arXiv:2612.00950](https://arxiv.org/abs/2612.00950), *Voxel Occupancy Thresholds and Local Diversion Control for Congestion Mitigation in Free-Flight Urban Air Mobility*) study Voxel Occupancy Thresholds and Local Diversion Control for Congestion Mitigation in Free-Flight Urban Air Mobility.

## Our Verified Contribution

1. **Universal airspace congestion-mitigation invariant proving diverting exact threshold excess `occ - cap` whenever `cap <= occ` restores safe voxel occupancy `occ - (occ - cap) = cap` while conserving aircraft count (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Urban Air Mobility Voxel-Occupancy Local-Diversion Safety Law) (Python `0/0/0`, `4d04de82a494c56c`):** exact-Q/integer verification.
