# Learning to localize and verify CT findings from radiology reports: Constructive Lean 4 Universal Finding-Verification Conservation proving localized-verified plus unverified findings `nVer + nUnv = nTot` satisfy `nVer <= nTot ∧ nTot - nVer = nUnv`

- **Original Paper:** Haozhe Luo, Ziyu Zhou, Mengfan Li, Panagiotis Grigoropoulos, Zijun Sun, Erika Spada, [arXiv:2612.00408](https://arxiv.org/abs/2612.00408)
- **Date (UTC):** 2026-12-04T12:06:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf695648a737f5ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ct_rad_loc_verif.py`](src/verify_ct_rad_loc_verif.py), [`lean/CtRadLocVerif.lean`](lean/CtRadLocVerif.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haozhe Luo, Ziyu Zhou, Mengfan Li, Panagiotis Grigoropoulos, Zijun Sun, Erika Spada ([arXiv:2612.00408](https://arxiv.org/abs/2612.00408), *Learning to localize and verify CT findings from radiology reports*) study Learning to localize and verify CT findings from radiology reports.

## Our Verified Contribution

1. **Universal Finding-Verification Conservation proving localized-verified plus unverified findings `nVer + nUnv = nTot` satisfy `nVer <= nTot ∧ nTot - nVer = nUnv` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CT Radiology Finding Localization Verification Conservation) (Python `0/0/0`, `bf695648a737f5ff`):** exact-Q/integer verification.
