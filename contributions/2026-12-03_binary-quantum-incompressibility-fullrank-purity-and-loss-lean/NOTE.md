# Quantum Incompressibility with a Binary Classical Reference: Constructive Lean 4 Unary Zero-Information Minimality, Full-Rank Ensemble Purity Gap & Fractional Loss Bound

- **Original Paper:** Wei Song & Xiao-Lan Zong, [arXiv:2612.03046](https://arxiv.org/abs/2612.03046)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4d5f38c53923853`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_binary_quantum_incompressibility.py`](src/verify_binary_quantum_incompressibility.py), [`lean/BinaryQuantumIncompressibility.lean`](lean/BinaryQuantumIncompressibility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Song and Xiao-Lan Zong ([arXiv:2612.03046](https://arxiv.org/abs/2612.03046), *Quantum incompressibility with a binary classical reference*) construct ensembles of two equiprobable full-rank quantum states where any fixed fractional reduction in quantum dimension incurs a strictly positive dimension-independent loss of mutual information, resolving the minimal binary classical reference case left open by Wolff et al.

## Our Verified Contribution

1. **Unary Zero-Information Minimality, Full-Rank Binary Ensemble Invariants & Uniform Fractional Loss Bound (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact minimality of `|X| = 2`: a unary classical reference carries `S - S = 0` Holevo mutual information identically; (b) exact cleared algebraic invariants of the binary equiprobable full-rank ensemble on `C^{2k}` (`0 < e < D`): strict full rank `0 < e < 2D - e`, unit trace, dimension-independent trace distance `1 - e/D`, and exact strict purity Jensen gap `2*k*(D - e)^2 > 0`; and (c) uniform fractional compression loss bound: `q*m <= p*d` (`p < q, d >= 1`) forces `q*(d - m) >= (q - p)*d > 0`.
2. **90-Case Full-Rank Binary Ensemble & Fractional Compression Audit (Python `0/0/0`):** Audits `60` even-dimensional full-rank binary ensembles (`d = 2..40`) and `30` fractional compression bounds.
