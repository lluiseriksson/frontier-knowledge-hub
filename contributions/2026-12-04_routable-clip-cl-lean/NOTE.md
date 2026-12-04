# Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning: Constructive Lean 4 Universal Routable-Expert Sparsity Bound proving routing each query to `kAct` specialized CLIP experts while keeping `kIdle >= 1` experts inactive (`kAct + kIdle = nExp`) strictly cuts forward expert cost `kAct * cExp < nExp * cExp` for `cExp >= 1`

- **Original Paper:** Qi Cheng, Kanglei Zhou, Hongwei Yan, Liyuan Wang, [arXiv:2612.05488](https://arxiv.org/abs/2612.05488)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cfa26d165e949b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_routable_clip_cl.py`](src/verify_routable_clip_cl.py), [`lean/RoutableClipCl.lean`](lean/RoutableClipCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qi Cheng, Kanglei Zhou, Hongwei Yan, Liyuan Wang ([arXiv:2612.05488](https://arxiv.org/abs/2612.05488), *Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning*) study Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning.

## Our Verified Contribution

1. **Universal Routable-Expert Sparsity Bound proving routing each query to `kAct` specialized CLIP experts while keeping `kIdle >= 1` experts inactive (`kAct + kIdle = nExp`) strictly cuts forward expert cost `kAct * cExp < nExp * cExp` for `cExp >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Routable CLIP Continual Experts Sparse Top-k Compute-Isolation Bound) (Python `0/0/0`, `6cfa26d165e949b7`):** exact-Q/integer verification.
