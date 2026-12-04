# Sweep #5323 — Native Evasion Is Not Removal: Recovery-Aware Evaluation and Pathway-Restricted Regeneration for Latent Watermarks: Constructive Lean 4 Universal Evasion-vs-Removal Separation proving that when `nRec >= 1` seemingly evaded watermarks remain recoverable (`nRec + nRem = nEvad`), genuine watermark removals are strictly fewer than naive detector evasions `nRem < nEvad ∧ nEvad - nRec = nRem` (`arXiv:2612.05397`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Hon Ming Yam, Chun Pong Lau ([arXiv:2612.05397](https://arxiv.org/abs/2612.05397))
- **Contribution:** `contributions/2026-12-04_lat-wm-evasion-lean` (#5159)
- **Verification:** Python `0/0/0` (`ae046a92a90fc7c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Evasion-vs-Removal Separation proving that when `nRec >= 1` seemingly evaded watermarks remain recoverable (`nRec + nRem = nEvad`), genuine watermark removals are strictly fewer than naive detector evasions `nRem < nEvad ∧ nEvad - nRec = nRem` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Latent-Watermark Native-Evasion vs True-Removal Recovery Gap Bound) (`0/0/0`):** exact arithmetic audit (`ae046a92a90fc7c2`).
