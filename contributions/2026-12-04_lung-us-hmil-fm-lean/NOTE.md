# Foundation Model-Enhanced Reliability-Aware Hierarchical Multiple Instance Learning for Lung Ultrasound Diagnosis: Constructive Lean 4 Universal Bag-Instance Filtering Conservation proving reliable selected frames `kSel <= kBag` satisfy `kSel + (kBag - kSel) = kBag`, with zero discarded frames iff full-bag retention holds (`kSel = kBag`)

- **Original Paper:** Jin Yang, Benjamin Tran, Jing Wang, Ming Chao, Tian Liu, [arXiv:2612.06082](https://arxiv.org/abs/2612.06082)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf454e901035d501`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lung_us_hmil_fm.py`](src/verify_lung_us_hmil_fm.py), [`lean/LungUsHmilFm.lean`](lean/LungUsHmilFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin Yang, Benjamin Tran, Jing Wang, Ming Chao, Tian Liu ([arXiv:2612.06082](https://arxiv.org/abs/2612.06082), *Foundation Model-Enhanced Reliability-Aware Hierarchical Multiple Instance Learning for Lung Ultrasound Diagnosis*) study Foundation Model-Enhanced Reliability-Aware Hierarchical Multiple Instance Learning for Lung Ultrasound Diagnosis.

## Our Verified Contribution

1. **Universal Bag-Instance Filtering Conservation proving reliable selected frames `kSel <= kBag` satisfy `kSel + (kBag - kSel) = kBag`, with zero discarded frames iff full-bag retention holds (`kSel = kBag`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lung-Ultrasound Hierarchical-MIL Reliable-Frame Selection Law) (Python `0/0/0`, `bf454e901035d501`):** exact-Q/integer verification.
