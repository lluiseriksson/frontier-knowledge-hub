# Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts: Constructive Lean 4 Universal clinical-triage safety criterion proving under `tp + fn = P`, zero missed abnormal radiographs (`fn = 0`) holds IFF every abnormal study is flagged for review (`tp = P`)

- **Original Paper:** Alikhan Nurkamal, Sultan Alshehhi, Bdour Babillie, Alaa Mostafa, [arXiv:2612.02748](https://arxiv.org/abs/2612.02748)
- **Date (UTC):** 2026-12-04T04:51:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8f930892c1b91e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cxr_triage_dn.py`](src/verify_cxr_triage_dn.py), [`lean/CxrTriageDn.lean`](lean/CxrTriageDn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alikhan Nurkamal, Sultan Alshehhi, Bdour Babillie, Alaa Mostafa ([arXiv:2612.02748](https://arxiv.org/abs/2612.02748), *Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts*) study Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts.

## Our Verified Contribution

1. **Universal clinical-triage safety criterion proving under `tp + fn = P`, zero missed abnormal radiographs (`fn = 0`) holds IFF every abnormal study is flagged for review (`tp = P`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chest-X-Ray Triage Zero-Missed-Abnormal Sensitivity Equivalence) (Python `0/0/0`, `b8f930892c1b91e9`):** exact-Q/integer verification.
