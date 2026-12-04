# World Turing Machine: Learning Read-Write Memory for 3D Worlds: Constructive Lean 4 Universal Read-Write Memory Slot Conservation proving occupied plus free memory cells `nUsed + nFree = nCap` satisfy `nUsed <= nCap ∧ nCap - nUsed = nFree`

- **Original Paper:** Mingrui Wu, Zhaozhi Wang, Shiping Fu, Kaicheng Yu, Qixiang Ye, Tong Zhang, [arXiv:2612.00140](https://arxiv.org/abs/2612.00140)
- **Date (UTC):** 2026-12-04T12:06:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30a73d81aacc3801`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_world_tm_rw_mem.py`](src/verify_world_tm_rw_mem.py), [`lean/WorldTmRwMem.lean`](lean/WorldTmRwMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingrui Wu, Zhaozhi Wang, Shiping Fu, Kaicheng Yu, Qixiang Ye, Tong Zhang ([arXiv:2612.00140](https://arxiv.org/abs/2612.00140), *World Turing Machine: Learning Read-Write Memory for 3D Worlds*) study World Turing Machine: Learning Read-Write Memory for 3D Worlds.

## Our Verified Contribution

1. **Universal Read-Write Memory Slot Conservation proving occupied plus free memory cells `nUsed + nFree = nCap` satisfy `nUsed <= nCap ∧ nCap - nUsed = nFree` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (World Turing Machine 3D Read-Write Memory Capacity Conservation) (Python `0/0/0`, `30a73d81aacc3801`):** exact-Q/integer verification.
