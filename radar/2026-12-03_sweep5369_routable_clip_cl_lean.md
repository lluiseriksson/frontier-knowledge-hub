# Sweep #5369 — Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning: Constructive Lean 4 Universal Routable-Expert Sparsity Bound proving routing each query to `kAct` specialized CLIP experts while keeping `kIdle >= 1` experts inactive (`kAct + kIdle = nExp`) strictly cuts forward expert cost `kAct * cExp < nExp * cExp` for `cExp >= 1` (`arXiv:2612.05488`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Qi Cheng, Kanglei Zhou, Hongwei Yan, Liyuan Wang ([arXiv:2612.05488](https://arxiv.org/abs/2612.05488))
- **Contribution:** `contributions/2026-12-04_routable-clip-cl-lean` (#5205)
- **Verification:** Python `0/0/0` (`6cfa26d165e949b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Routable-Expert Sparsity Bound proving routing each query to `kAct` specialized CLIP experts while keeping `kIdle >= 1` experts inactive (`kAct + kIdle = nExp`) strictly cuts forward expert cost `kAct * cExp < nExp * cExp` for `cExp >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Routable CLIP Continual Experts Sparse Top-k Compute-Isolation Bound) (`0/0/0`):** exact arithmetic audit (`6cfa26d165e949b7`).
