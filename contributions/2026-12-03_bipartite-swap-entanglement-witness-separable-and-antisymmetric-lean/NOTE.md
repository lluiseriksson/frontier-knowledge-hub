# Verifiable High-Dimensional Entanglement Witnesses: Constructive Lean 4 Dimension-Universal Swap Witness Separable Positivity & Antisymmetric Detection

- **Original Paper:** Yasmin Bougammoura & Martin Plavala, [arXiv:2612.01217](https://arxiv.org/abs/2612.01217)
- **Date (UTC):** 2026-12-03T02:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b975feb0c68489a`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_entanglement_witness_swap.py`](src/verify_entanglement_witness_swap.py), [`lean/EntanglementWitnessSwap.lean`](lean/EntanglementWitnessSwap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yasmin Bougammoura and Martin Plávala ([arXiv:2612.01217](https://arxiv.org/abs/2612.01217), *Learning Verifiable Entanglement Witnesses in High-Dimensional Systems*) develop machine-learning methods to construct verifiable entanglement witnesses for high-dimensional bipartite quantum systems.

## Our Verified Contribution

1. **Dimension-Universal Swap Entanglement Witness `W = S` (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for EVERY local dimension `d : Nat`: (a) exact product-state identity `⟨u ⊗ v, S(u ⊗ v)⟩ = ⟨u, v⟩^2 >= 0`; (b) universal separable convex-mixture nonnegativity `Tr(S ρ_sep) >= 0`; (c) universal antisymmetric entanglement detection `⟨A, S A⟩ = -‖A‖^2 <= 0` (strictly negative for every nonzero antisymmetric bipartite state); and (d) exact Werner symmetric/antisymmetric subspace dimension split `d(d+1) + d(d-1) = 2 d^2`, `d(d+1) - d(d-1) = 2 d`.
2. **1,540-Check `d=2, 3, 4` Swap-Witness & Werner Audit (Python `0/0/0`):** Audits 768 product-state witness identities, 768 antisymmetric negativity certificates, and 4 Werner-threshold subspace splits.
