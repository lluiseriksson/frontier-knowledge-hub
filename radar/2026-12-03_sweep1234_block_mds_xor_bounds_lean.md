# Sweep #1234 — Binary Addition Sequence Length of Block MDS Matrices: Constructive Lean 4 Universal Strict Monotonicity (s+1)^3 > s^2*(s+2), s=4 Ceiling Dominance (> 7k) & Zero-Axiom [] MDS-XOR Kernel (`arXiv:2612.03031`)

- **Date (UTC):** 2026-12-03T15:43:20Z
- **Original author(s):** Jianhua Wang, Chunhuan Zhao, Zhen Liu, Siwei Sun ([arXiv:2612.03031](https://arxiv.org/abs/2612.03031))
- **Contribution:** `contributions/2026-12-03_block-mds-xor-bounds-lean` (#1187)
- **Verification:** Python `0/0/0` (`a0d92a9190ac643a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Block-MDS XOR Lower-Bound Monotonicity & `s = 4` Dominance (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(s+1)^3 > s^2*(s+2)` and `7*k < f`.
  - **Exact-Q MDS-XOR Audit (`0/0/0`):** checks refined lower & upper bounds for `s = 4..8`.
