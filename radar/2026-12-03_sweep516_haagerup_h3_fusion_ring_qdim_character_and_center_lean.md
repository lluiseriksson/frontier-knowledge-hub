# Sweep #516 — Haagerup H_3 Non-Invertible Fusion Ring: Constructive Lean 4 Proof of Universal Z[d]/(d^2-3d-1) Quantum-Dimension Character, Central T_rho & 216-Triple Associativity Cert (`arXiv:2612.02358`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Justin Kaidi ([arXiv:2612.02358](https://arxiv.org/abs/2612.02358))
- **Contribution:** `contributions/2026-12-03_haagerup-h3-fusion-ring-qdim-character-and-center-lean` (#500)
- **Verification:** Python `0/0/0` (`fd78f790fd3749f1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quantum-Dimension Character & 216-Triple Cert (Lean 4 `3/3`, `0 Classical.choice`):** certifies all 216 associativity triples + `eq:fusion` + `T_ρ²` (`[propext]`) and proves `qdim : Z[H_3] -> Z[d]/(d²-3d-1)` and centrality of `T_ρ` universally.
  - **Exact Spectral & Center Audit (`0/0/0`):** confirms `det(xI - N_ρ) = (x²-3x-1)(x-1)²(x+1)²`, deg-4 minpoly, and `dim Z(Z[H_3]) = 3`.
