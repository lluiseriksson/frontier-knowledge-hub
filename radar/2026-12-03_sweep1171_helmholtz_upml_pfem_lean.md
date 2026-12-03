# Sweep #1171 — Wavenumber-Explicit High-Order FEM for Helmholtz UPML Scattering: Constructive Lean 4 Universal p-FEM Order Pollution Suppression (0 < r < D -> r^(p+1)*D^p < r^p*D^(p+1)) & Zero-Axiom [] Kernel (`arXiv:2612.03546`)

- **Date (UTC):** 2026-12-03T14:18:29Z
- **Original author(s):** Yonglin Li, Yihan Wang, Juntao You ([arXiv:2612.03546](https://arxiv.org/abs/2612.03546))
- **Contribution:** `contributions/2026-12-03_helmholtz-upml-pfem-lean` (#1129)
- **Verification:** Python `0/0/0` (`6935074277626991`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal `p`-FEM Order Pollution Suppression `(kh)^(p+1) < (kh)^p` (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact geometric order decay.
  - **Exact-Q 5-Order Pollution Audit (`0/0/0`):** verifies exact 1/9 per-order contraction.
