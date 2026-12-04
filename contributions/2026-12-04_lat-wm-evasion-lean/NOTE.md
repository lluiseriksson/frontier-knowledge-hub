# Native Evasion Is Not Removal: Recovery-Aware Evaluation and Pathway-Restricted Regeneration for Latent Watermarks: Constructive Lean 4 Universal Evasion-vs-Removal Separation proving that when `nRec >= 1` seemingly evaded watermarks remain recoverable (`nRec + nRem = nEvad`), genuine watermark removals are strictly fewer than naive detector evasions `nRem < nEvad ∧ nEvad - nRec = nRem`

- **Original Paper:** Hon Ming Yam, Chun Pong Lau, [arXiv:2612.05397](https://arxiv.org/abs/2612.05397)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae046a92a90fc7c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lat_wm_evasion.py`](src/verify_lat_wm_evasion.py), [`lean/LatWmEvasion.lean`](lean/LatWmEvasion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hon Ming Yam, Chun Pong Lau ([arXiv:2612.05397](https://arxiv.org/abs/2612.05397), *Native Evasion Is Not Removal: Recovery-Aware Evaluation and Pathway-Restricted Regeneration for Latent Watermarks*) study Native Evasion Is Not Removal: Recovery-Aware Evaluation and Pathway-Restricted Regeneration for Latent Watermarks.

## Our Verified Contribution

1. **Universal Evasion-vs-Removal Separation proving that when `nRec >= 1` seemingly evaded watermarks remain recoverable (`nRec + nRem = nEvad`), genuine watermark removals are strictly fewer than naive detector evasions `nRem < nEvad ∧ nEvad - nRec = nRem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Latent-Watermark Native-Evasion vs True-Removal Recovery Gap Bound) (Python `0/0/0`, `ae046a92a90fc7c2`):** exact-Q/integer verification.
