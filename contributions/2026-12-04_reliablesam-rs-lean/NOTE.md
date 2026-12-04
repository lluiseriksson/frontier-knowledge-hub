# ReliableSAM-RS: Learning When and How to Repair Remote Sensing Masks: Constructive Lean 4 Universal selective-refinement efficiency proving triggering mask repair only on uncertain polygons (`nRep < nAll`) strictly lowers refinement compute for every positive per-mask cost `1 <= t` (`t * nRep < t * nAll`)

- **Original Paper:** Youlin Li, Hongjie He, Yu Li, Tianlong Liang, Jingyu Zhao, Jonathan Li, [arXiv:2612.02047](https://arxiv.org/abs/2612.02047)
- **Date (UTC):** 2026-12-04T09:44:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41af4c99ff67d604`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reliablesam_rs.py`](src/verify_reliablesam_rs.py), [`lean/ReliablesamRs.lean`](lean/ReliablesamRs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youlin Li, Hongjie He, Yu Li, Tianlong Liang, Jingyu Zhao, Jonathan Li ([arXiv:2612.02047](https://arxiv.org/abs/2612.02047), *ReliableSAM-RS: Learning When and How to Repair Remote Sensing Masks*) study ReliableSAM-RS: Learning When and How to Repair Remote Sensing Masks.

## Our Verified Contribution

1. **Universal selective-refinement efficiency proving triggering mask repair only on uncertain polygons (`nRep < nAll`) strictly lowers refinement compute for every positive per-mask cost `1 <= t` (`t * nRep < t * nAll`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReliableSAM-RS Selective Remote-Sensing Mask-Repair Compute Dominance) (Python `0/0/0`, `41af4c99ff67d604`):** exact-Q/integer verification.
