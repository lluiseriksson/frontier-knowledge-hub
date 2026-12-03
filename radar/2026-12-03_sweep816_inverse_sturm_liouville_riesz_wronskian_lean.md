# Sweep #816 — Riesz Bases & Inverse Sturm-Liouville Problems: Constructive Lean 4 Universal Discrete Wronskian Conservation, Riesz Frame Bounds & Zero-Axiom [] Lagrange-Green Kernel (`arXiv:2612.04262`)

- **Date (UTC):** 2026-12-03T09:22:25Z
- **Original author(s):** Juan D. Cardona-Gutierrez, Vladislav V. Kravchenko & Sergii M. Torba ([arXiv:2612.04262](https://arxiv.org/abs/2612.04262))
- **Contribution:** `contributions/2026-12-03_inverse-sturm-liouville-riesz-wronskian-lean` (#788)
- **Verification:** Python `0/0/0` (`e60f0ffa6b11c69e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Discrete SL Wronskian Conservation & Riesz Frame Bounds (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `W_1 = W_0` for arbitrary potentials and universal Riesz bounds `[3, 7]`.
  - **9-Site Wronskian & Exact Lagrange-Green Identity Audit (`0/0/0`):** verifies `(lam1-lam2)*sum u_n w_n = W_N - W_0` and `121/121` Riesz frame checks.
