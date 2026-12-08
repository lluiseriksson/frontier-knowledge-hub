# Cycle #2130 — Winternitz Threshold Hash Checksum & Binding Bounds (`arXiv:2612.11465`)

- **Paper:** Anis Bkakria, *One Round or Two? Stateful Threshold Hash-Based Signatures from Symmetric Primitives*, [`arXiv:2612.11465`](https://arxiv.org/abs/2612.11465) (`cs.CR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_winternitz_checksum_incomparability.py`](./verify_winternitz_checksum_incomparability.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/WinternitzChecksumIncomparability.lean`](./lean/WinternitzChecksumIncomparability.lean)

## Verified Core Results
1. **WOTS+ Checksum Dominance Incomparability (`eq:app-digit-inj`, `eq:app-checksum-position`, `eq:app-incomparable`):** Exact integer/rational checks confirming $S(d) = p_m B - \sum_{j=0}^{p_m-1} m_j(d) \ge 0$ guarantees incomparable base-$w$ codewords $(m(d), c(d)) \not\le (m(d'), c(d'))$ for all distinct $d \ne d'$.
2. **Collision Binding Clamped Cap (`F-r2-qrom.tex`):** Exact rational checks on birthday binding bound $\min(1, 4 Q^2 / D_H) \in [0, 1]$.
