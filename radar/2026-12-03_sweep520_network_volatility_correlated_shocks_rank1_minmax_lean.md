# Sweep #520 — Network Volatility Under Correlated Shocks: Constructive Lean 4 Proof of Lemma lemma:min-max Worst-Case Rank-1 Bound, Eigenvector Sharpness & Zero-Axiom 3-Node Leontief Cert (`arXiv:2612.02154`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Leonardo Cianfanelli, Luca Damonte & Giacomo Como ([arXiv:2612.02154](https://arxiv.org/abs/2612.02154))
- **Contribution:** `contributions/2026-12-03_network-volatility-correlated-shocks-rank1-minmax-lean` (#504)
- **Verification:** Python `0/0/0` (`c22f26f17513659b`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Dimension-Universal `Lemma lemma:min-max` & Zero-Axiom Leontief Cert (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `Tr(S u u^T) = u^T S u`, `Tr(S K) <= λ Tr(K)` for arbitrary PSD sums, eigenvector rank-1 sharpness, and 3-node Leontief cert with `[]` axioms.
  - **Exact Leontief Intervention & 157-Case PSD Audit (`0/0/0`):** verifies `M=(I-A)^{-1}`, `λ_max = 4`, targeted intervention drop `4 -> 1`, and `157` exact PSD trace inequalities.
