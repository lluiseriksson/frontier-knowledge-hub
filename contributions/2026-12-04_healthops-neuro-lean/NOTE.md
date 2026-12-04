# HealthOpsBench: Administrative Work in Outpatient Neurology: Constructive Lean 4 Universal Clinical-Backlog Reduction proving automating `1 <= kAuto <= nTot` outpatient administrative tasks strictly shrinks manual clinician queue `nTot - kAuto < nTot` with exact case conservation `(nTot - kAuto) + kAuto = nTot`

- **Original Paper:** Umang Malik, Sohil Bhagat, Mayank Kumar, Shuvi Shrivastava, Suhana Bedi, Aditya Narayan, [arXiv:2612.06078](https://arxiv.org/abs/2612.06078)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae75e1739306ab2e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_healthops_neuro.py`](src/verify_healthops_neuro.py), [`lean/HealthopsNeuro.lean`](lean/HealthopsNeuro.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Umang Malik, Sohil Bhagat, Mayank Kumar, Shuvi Shrivastava, Suhana Bedi, Aditya Narayan ([arXiv:2612.06078](https://arxiv.org/abs/2612.06078), *HealthOpsBench: Administrative Work in Outpatient Neurology*) study HealthOpsBench: Administrative Work in Outpatient Neurology.

## Our Verified Contribution

1. **Universal Clinical-Backlog Reduction proving automating `1 <= kAuto <= nTot` outpatient administrative tasks strictly shrinks manual clinician queue `nTot - kAuto < nTot` with exact case conservation `(nTot - kAuto) + kAuto = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HealthOpsBench Outpatient-Neurology Administrative Offload Conservation) (Python `0/0/0`, `ae75e1739306ab2e`):** exact-Q/integer verification.
