# A Mixed-State Topological Invariant: Constructive Lean 4 Zero-Axiom Local-Reversibility Equivalence, DPI-Monotone Phase Invariance & Irreversible Depolarization Contraction

- **Original Paper:** Timothy H. Hsieh, Isaac H. Kim, Shengqi Sang & Zijian Song, [arXiv:2612.00971](https://arxiv.org/abs/2612.00971)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66bcb0158e3ce956`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_mixed_state_topo_inv.py`](src/verify_mixed_state_topo_inv.py), [`lean/MixedStateTopoInv.lean`](lean/MixedStateTopoInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Timothy H. Hsieh, Isaac H. Kim, Shengqi Sang, and Zijian Song ([arXiv:2612.00971](https://arxiv.org/abs/2612.00971), *A Mixed-state Topological Invariant*) define a topological invariant characterizing mixed-state phases of matter and prove its invariance under locally reversible constant-depth quantum channels, showing local reversibility is also necessary.

## Our Verified Contribution

1. **Zero-Axiom Local-Reversibility Equivalence, Automatic DPI-Monotone Phase Invariance & Depolarizing Contraction (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Over any monoid of local quantum channels `ChannelMonoid State Chan`: (a) **ZERO-AXIOM `[]`** proof that two-way local reversibility `LocRev M` is an equivalence relation partitioning mixed-state phases; (b) automatic phase invariance: ANY Data-Processing-Inequality monotone `Φ` (`∀ E ρ, Φ (E ρ) <= Φ ρ`) is strictly constant across every locally reversible phase (`LocRev M ρ σ → Φ ρ = Φ σ`), AND any strict drop `Φ (D ρ) < Φ ρ` precludes local reversibility (`¬∃ R, R (D ρ) = ρ`); and (c) exact cleared-denominator Renyi-2 depolarizing contraction `(r b)^2 < (m b)^2` for `0 <= r < m, b ≠ 0`.
2. **298-Check Mixed-State Channel & SCC Phase Audit (Python `0/0/0`):** Audits 17 reversible flip channels, 153 depolarizing DPI-contraction checks, 128 strict-irreversibility witnesses, and a 6-state SCC phase-class graph.
