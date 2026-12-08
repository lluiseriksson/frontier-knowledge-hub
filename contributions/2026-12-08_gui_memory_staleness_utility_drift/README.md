# Cycle #2108 — GUI Agent Memory Staleness & Utility Drift Identity (`arXiv:2612.11614`)

- **Paper:** Jinmyeong An, Solee Im, Seonjeong Hwang, *When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift*, [`arXiv:2612.11614`](https://arxiv.org/abs/2612.11614) (`cs.AI`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gui_memory_staleness_utility_drift.py`](./verify_gui_memory_staleness_utility_drift.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GuiMemoryStalenessUtilityDrift.lean`](./lean/GuiMemoryStalenessUtilityDrift.lean)

## Verified Core Results
1. **Memory Staleness Rate (`webarena_drift.tex`):** Exact rational checks on $\text{MSR} = \text{stale} / (\text{stale} + \text{fresh}) \in [0, 1]$ and complementary freshness conservation $\text{MSR} + \text{fresh}/|M| = 1$.
2. **Memory Utility & Environment Drift Decomposition (`webarena_drift.tex`, `appendix.tex`):** Exact identity verifying $U(M, E_0) - U(M, E_1) = (\text{SR}(M \mid E_0) - \text{SR}(M \mid E_1)) - (\text{SR}(\emptyset \mid E_0) - \text{SR}(\emptyset \mid E_1))$ across multi-seed environment drift runs!
