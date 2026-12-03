# Sweep #1125 — Unified Convex Low-Rank SDP: Constructive Lean 4 Universal 2x2 Diagonally-Dominant (DD) Cone Containment Inside the PSD Cone, Universal DD Schur-Determinant Nonnegativity & Zero-Axiom [] DD-QP Kernel (`arXiv:2612.03751`)

- **Date (UTC):** 2026-12-03T14:18:24Z
- **Original author(s):** Huikang Liu, Yicheng Huang, Yiheng Xiao, Dongdong Ge, Yinyu Ye ([arXiv:2612.03751](https://arxiv.org/abs/2612.03751))
- **Contribution:** `contributions/2026-12-03_convex-lowrank-sdp-dd-lean` (#1083)
- **Verification:** Python `0/0/0` (`ad89ccc55426de7f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2x2 DD-Cone ⊆ PSD Inclusion & Schur Determinant `>= 0` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact inner-cone soundness.
  - **Exact-Q DD-QP PSD Audit (`0/0/0`):** verifies `det = 17/8 > 0` and nonneg quadratic forms.
