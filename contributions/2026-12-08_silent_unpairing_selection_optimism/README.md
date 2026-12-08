# Cycle #2196 — Silent Unpairing Selection Optimism & Variance Coupling (`arXiv:2612.11286`)

- **Paper:** Mingyu Du et al., *Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias*, [`arXiv:2612.11286`](https://arxiv.org/abs/2612.11286) (`cs.LG`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_silent_unpairing_selection_optimism.py`](./verify_silent_unpairing_selection_optimism.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SilentUnpairingSelectionOptimism.lean`](./lean/SilentUnpairingSelectionOptimism.lean)

## Verified Core Results
1. **Selected-Placement Optimism Bias (`prop:harvest`):** Exact finite-outcome verification that $\mathcal{O} := \mathbb{E}[D_J - \mu_J] \ge \max_j \mu_j - \mathbb{E}[\mu_J] \ge 0$ for argmax selector $J \in \arg\max_j D_j$ across paired probe candidates.
2. **Coupling vs. Unpaired Variance Gap (`lem:coupling-estimands`):** Exact rational checks on $\operatorname{Var}(A - B) = \operatorname{Var}(A) + \operatorname{Var}(B) - 2\operatorname{Cov}(A, B) \ge 0$ under paired vs. silent-unpaired probes.
