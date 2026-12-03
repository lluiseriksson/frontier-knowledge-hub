# Binary Addition Sequence Length of Block MDS Matrices: Constructive Lean 4 Universal Strict Monotonicity (s+1)^3 > s^2*(s+2), s=4 Ceiling Dominance (> 7k) & Zero-Axiom [] MDS-XOR Kernel

- **Original Paper:** Jianhua Wang, Chunhuan Zhao, Zhen Liu, Siwei Sun, [arXiv:2612.03031](https://arxiv.org/abs/2612.03031)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0d92a9190ac643a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_block_mds_xor_bounds.py`](src/verify_block_mds_xor_bounds.py), [`lean/BlockMdsXorBounds.lean`](lean/BlockMdsXorBounds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianhua Wang, Chunhuan Zhao, Zhen Liu, and Siwei Sun ([arXiv:2612.03031](https://arxiv.org/abs/2612.03031), *Bounds on the Binary Addition Sequence Length of Block MDS Matrices*) prove lower bounds f_xor(4, k) >= ceil((36k + 8)/5) for k >= 4 and f_xor(s, k) >= ceil(9*s^2*k/(4*(s+1))) for s >= 5 on two-input XOR gate counts of block MDS matrices.

## Our Verified Contribution

1. **Universal Block-MDS XOR Lower-Bound Strict Monotonicity (`(s+1)^3 - s^2*(s+2) = s^2 + 3*s + 1 > 0`), Universal `s = 4` Ceiling Dominance (`36*k + 8 <= 5*f -> 7*k < f`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact algebraic monotonicity and ceiling bounds.
2. **Exact-Q Block-MDS Table Consistency Audit (`s = 4..8, k = 4, 8`, Python `0/0/0`):** certifies `f_xor(4,4) >= 31`, `f_xor(4,8) >= 60`, and all refined bounds.
