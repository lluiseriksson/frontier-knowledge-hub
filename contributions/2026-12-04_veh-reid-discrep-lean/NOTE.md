# Focus then Discriminate: Discrepancy-Guided Visual Refinement for Multi-modal Vehicle Re-Identification: Constructive Lean 4 Universal discrepancy symmetry proving the absolute modality discrepancy `(fRgb - fIr).natAbs` between RGB and infrared vehicle embeddings is strictly symmetric (`(fRgb - fIr).natAbs = (fIr - fRgb).natAbs`)

- **Original Paper:** Changwei Peng, Tong Ding, Guangyu Huo, Yongxiang Li, Xu Wang, Yuan Sun, [arXiv:2612.01351](https://arxiv.org/abs/2612.01351)
- **Date (UTC):** 2026-12-04T09:45:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4a807cffb3152ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_veh_reid_discrep.py`](src/verify_veh_reid_discrep.py), [`lean/VehReidDiscrep.lean`](lean/VehReidDiscrep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Changwei Peng, Tong Ding, Guangyu Huo, Yongxiang Li, Xu Wang, Yuan Sun ([arXiv:2612.01351](https://arxiv.org/abs/2612.01351), *Focus then Discriminate: Discrepancy-Guided Visual Refinement for Multi-modal Vehicle Re-Identification*) study Focus then Discriminate: Discrepancy-Guided Visual Refinement for Multi-modal Vehicle Re-Identification.

## Our Verified Contribution

1. **Universal discrepancy symmetry proving the absolute modality discrepancy `(fRgb - fIr).natAbs` between RGB and infrared vehicle embeddings is strictly symmetric (`(fRgb - fIr).natAbs = (fIr - fRgb).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Modal Vehicle Re-ID Cross-Modal Discrepancy Symmetry) (Python `0/0/0`, `e4a807cffb3152ed`):** exact-Q/integer verification.
