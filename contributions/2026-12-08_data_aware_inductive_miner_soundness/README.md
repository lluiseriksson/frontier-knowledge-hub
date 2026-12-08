# Cycle #2023 — Data-Aware Inductive Miner Cut Partitions & Guard Determinism (`arXiv:2612.11704`)

- **Paper:** Margarida Ferreira, In\^es Lynce, Ruben Martins, Alessandro Gianola, *Data-Aware Inductive Miner (Extended Version)*, [`arXiv:2612.11704`](https://arxiv.org/abs/2612.11704) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact verifier: [`verify_data_aware_inductive_miner_soundness.py`](./verify_data_aware_inductive_miner_soundness.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DataAwareInductiveMinerSoundness.lean`](./lean/DataAwareInductiveMinerSoundness.lean)

## Verified Core Results
1. **Cut Alphabet Partition & Exclusive-Choice Cross-Branch Isolation (`def:Cut`, `def:Exclusive-choice cut`):** Verifies pairwise-disjoint non-empty activity partitions $\Sigma_L = \bigsqcup_{i=1}^n \Sigma_i$ ($n \ge 2$) and absence of directly-follows edges $a \not\mapsto_L b$ across distinct exclusive-choice branches $\Sigma_i, \Sigma_j$.
2. **Branch Guard Mutual Exclusivity, Completeness & Soundness (`prop:Soundness`, `appendix-redo-loop`):** Exact symbolic/combinatorial checks of Data-Aware Process Tree (DAPT) branch guards $(p_1, \dots, p_n)$ satisfying $\bigvee_{i=1}^n p_i(x) = \text{true}$ and $i \ne j \implies \neg(p_i(x) \wedge p_j(x))$, enforcing 1-hot branch enabling $\sum_{i=1}^n \mathbf{1}[p_i(x)] = 1$ (including loop-redo guard $p_\omega$ vs body branches $p_i$) without data deadlocks or ambiguity.
