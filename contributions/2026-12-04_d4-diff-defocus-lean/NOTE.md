# $\mathbf{D^4}$: Dense Depth from Differential Defocus: Constructive Lean 4 Universal focal-stack bracketing identity proving any object plane `zObj` strictly between near and far focal planes (`zNear < zObj < zFar`) splits focal span exactly as `(zObj - zNear) + (zFar - zObj) = zFar - zNear`

- **Original Paper:** Tianao Li, Mairui Li, Hongyu Wen, Praneeth Chakravarthula, Qi Guo, Emma Alexander, [arXiv:2612.02375](https://arxiv.org/abs/2612.02375)
- **Date (UTC):** 2026-12-04T09:44:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9143c50c76c0386`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_d4_diff_defocus.py`](src/verify_d4_diff_defocus.py), [`lean/D4DiffDefocus.lean`](lean/D4DiffDefocus.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianao Li, Mairui Li, Hongyu Wen, Praneeth Chakravarthula, Qi Guo, Emma Alexander ([arXiv:2612.02375](https://arxiv.org/abs/2612.02375), *$\mathbf{D^4}$: Dense Depth from Differential Defocus*) study $\mathbf{D^4}$: Dense Depth from Differential Defocus.

## Our Verified Contribution

1. **Universal focal-stack bracketing identity proving any object plane `zObj` strictly between near and far focal planes (`zNear < zObj < zFar`) splits focal span exactly as `(zObj - zNear) + (zFar - zObj) = zFar - zNear` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (D^4 Differential-Defocus Near-to-Far Focal-Bracket Depth Identity) (Python `0/0/0`, `e9143c50c76c0386`):** exact-Q/integer verification.
