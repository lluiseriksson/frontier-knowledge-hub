# Minimal Surfaces & Disconnection in Strongly Correlated Percolation: Constructive Lean 4 Universal 5-Bond Planar Wheatstone Self-Duality P_5(p) + P_5(1-p) = 1 + TWO Zero-Axiom [] 32-State & Russo Kernels

- **Original Paper:** Alberto Chiarini, Stephen Muirhead, Maximilian Nitzschner, [arXiv:2612.04062](https://arxiv.org/abs/2612.04062)
- **Date (UTC):** 2026-12-03T10:29:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`094c23f31283e9af`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_percolation_self_dual_wheatstone.py`](src/verify_percolation_self_dual_wheatstone.py), [`lean/PercolationSelfDualWheatstone.lean`](lean/PercolationSelfDualWheatstone.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alberto Chiarini, Stephen Muirhead, and Maximilian Nitzschner ([arXiv:2612.04062](https://arxiv.org/abs/2612.04062), *Minimal surfaces and disconnection in strongly correlated percolation models*) establish disconnection and minimal-surface asymptotics in strongly correlated percolation models.

## Our Verified Contribution

1. **Universal Harris-Kesten 5-Bond Planar Wheatstone Self-Duality `P_5(a/D) + P_5((D-a)/D) = 1` + TWO Zero-Axiom `[]` Exhaustive 32-State Primal/Dual Partition & Critical/Russo `P_5'(1/2) = 13/8` Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact degree-5 polynomial self-duality identity for all rational `p = a/D`, and exhaustively certifies over all `32` bond configurations that every state has either a primal crossing or a dual cut (never both) with zero axioms.
2. **32-State Boltzmann Crossing Polynomial, Self-Duality & Russo-Margulis Amplification Audit (Python `0/0/0`):** verifies exact polynomial agreement `2p^2 + 2p^3 - 5p^4 + 2p^5`, `P_5(1/2) = 1/2`, and `P_5'(1/2) = 13/8 > 1`.
