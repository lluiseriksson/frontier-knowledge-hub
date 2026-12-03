# Sweep #744 — Four-Window Pearson Determinants & Irrationality Measure of zeta(3) < 4.62: Constructive Lean 4 Universal Apery Casorati-Wronskian Conservation & 2 Zero-Axiom [] Recurrence/Record-Chain Kernels (`arXiv:2612.04171`)

- **Date (UTC):** 2026-12-03T07:03:06Z
- **Original author(s):** Morley Davidson & Aravind Raja ([arXiv:2612.04171](https://arxiv.org/abs/2612.04171))
- **Contribution:** `contributions/2026-12-03_zeta3-pearson-irrationality-apery-wronskian-and-record-chain-lean` (#719)
- **Verification:** Python `0/0/0` (`467bfe802b2d3540`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Apery Casorati-Wronskian Conservation & 2 Zero-Axiom `[]` Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves `cNext*W_n = cPrev*W_{n-1}`, `17^2 - 2*12^2 = 1`, and `2 < 4.62 < 5.513891 < 13.41782`.
  - **Exact `n = 0..12` Apery Recurrence & 12-Digit `zeta(3)` Audit (`0/0/0`):** verifies `2*lcm(1..n)^3 * a_n in Z`, Wronskians `6/(n+1)^3`, and rational monotonicity.
