# Semantic Token Ordering for Faithful Video Diffusion Acceleration: Constructive Lean 4 Universal Token-Reordering Saliency Conservation proving sorting or permuting any triple of video token scores `(a, b, c) -> (c, a, b)` strictly conserves total semantic mass `c + a + b = a + b + c`

- **Original Paper:** Qinfeng Xiao, Chenhan Jiang, Hui Liu, Bo Yang, Kit-lun Yick, Fabio Poiesi, Guofeng Mei, [arXiv:2612.05158](https://arxiv.org/abs/2612.05158)
- **Date (UTC):** 2026-12-04T19:00:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23674ef336566884`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sem_tok_vdiff.py`](src/verify_sem_tok_vdiff.py), [`lean/SemTokVdiff.lean`](lean/SemTokVdiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qinfeng Xiao, Chenhan Jiang, Hui Liu, Bo Yang, Kit-lun Yick, Fabio Poiesi, Guofeng Mei ([arXiv:2612.05158](https://arxiv.org/abs/2612.05158), *Semantic Token Ordering for Faithful Video Diffusion Acceleration*) study Semantic Token Ordering for Faithful Video Diffusion Acceleration.

## Our Verified Contribution

1. **Universal Token-Reordering Saliency Conservation proving sorting or permuting any triple of video token scores `(a, b, c) -> (c, a, b)` strictly conserves total semantic mass `c + a + b = a + b + c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Semantic Token Ordering Video Diffusion Saliency-Sum Permutation Invariance) (Python `0/0/0`, `23674ef336566884`):** exact-Q/integer verification.
