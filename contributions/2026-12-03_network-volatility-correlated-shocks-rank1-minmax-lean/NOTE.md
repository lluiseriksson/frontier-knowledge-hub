# Network Volatility Under Correlated Shocks: Constructive Lean 4 Proof of Lemma lemma:min-max Worst-Case Rank-1 Bound, Eigenvector Sharpness & Zero-Axiom 3-Node Leontief Cert

- **Original Paper:** Leonardo Cianfanelli, Luca Damonte & Giacomo Como, [arXiv:2612.02154](https://arxiv.org/abs/2612.02154)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c22f26f17513659b`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_network_volatility_minmax.py`](src/verify_network_volatility_minmax.py), [`lean/NetworkVolatilityMinMax.lean`](lean/NetworkVolatilityMinMax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonardo Cianfanelli, Luca Damonte, and Giacomo Como ([arXiv:2612.02154](https://arxiv.org/abs/2612.02154), *Targeting Interventions for Volatility Reduction in Network Systems---Part II: Correlated Shocks*) prove `Lemma lemma:min-max` showing that worst-case network volatility `max_{K >= 0, Tr(K) <= 1} Tr(S K)` under correlated shocks equals the spectral radius `λ_max(S)` and is achieved by a rank-1 shock `K^* = u u^T` aligned with the top eigenvector.

## Our Verified Contribution

1. **Dimension-Universal Proof of `Lemma lemma:min-max` & Zero-Axiom 3-Node Leontief Cert (Lean 4):** Proves constructively for EVERY dimension `n : Nat` (`0 Classical.choice`, `4/4` theorems): (a) exact trace–outer-product identity `Tr(S (u u^T)) = u^T S u` (even for non-symmetric `S`!); (b) worst-case PSD bound `Tr(S K) <= λ * Tr(K)` for EVERY nonnegative sum of rank-1 shocks `K = sum w_r v_r v_r^T`; (c) exact rank-1 achievement `Tr(S (u u^T)) = λ * Tr(u u^T)` at any eigenvector `S u = λ u`; AND (d) **ZERO-AXIOM (`[]`)** certification of the 3-node Leontief network `M = (I - A)^{-1}` (`λ_max = 4`, `Tr(S u u^T) = 100 Tr(u u^T)`)!
2. **Exact Leontief Network Intervention & 157-Case PSD Trace Audit (Python `0/0/0`):** Verifies the exact 3-node Leontief inverse `M = (I - A)^{-1}`, `λ_max = 4` rank-1 achievement, exact targeted intervention drop `4 -> 1`, and `157` exact PSD trace-bound checks.
