# ReferClearly - Enabling Referring Segmentation on Specialized Domains with Expressions from Reinforcement Learning Enhanced VLMs: Constructive Lean 4 Universal Segmentation IoU Denominator Bound proving for prediction area `p`, ground truth `g`, and intersection `inter <= p`, `inter <= g`, the union `p + g - inter` bounds `inter` and recovers `p + g = (p + g - inter) + inter`

- **Original Paper:** Tristan Piater, Björn Barz, Alexander Freytag, Florian Sprick, Joachim Denzler, [arXiv:2612.05643](https://arxiv.org/abs/2612.05643)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c773468b7ac2c77b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_referclearly_seg.py`](src/verify_referclearly_seg.py), [`lean/ReferclearlySeg.lean`](lean/ReferclearlySeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tristan Piater, Björn Barz, Alexander Freytag, Florian Sprick, Joachim Denzler ([arXiv:2612.05643](https://arxiv.org/abs/2612.05643), *ReferClearly - Enabling Referring Segmentation on Specialized Domains with Expressions from Reinforcement Learning Enhanced VLMs*) study ReferClearly - Enabling Referring Segmentation on Specialized Domains with Expressions from Reinforcement Learning Enhanced VLMs.

## Our Verified Contribution

1. **Universal Segmentation IoU Denominator Bound proving for prediction area `p`, ground truth `g`, and intersection `inter <= p`, `inter <= g`, the union `p + g - inter` bounds `inter` and recovers `p + g = (p + g - inter) + inter` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReferClearly Referring-Segmentation Mask Inclusion-Exclusion IoU Bound) (Python `0/0/0`, `c773468b7ac2c77b`):** exact-Q/integer verification.
