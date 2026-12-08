# The Dynamic DRF Family: Rollback, Catch-up, and Precomputed Allocation

- **arXiv ID:** `2612.10904` (`cs.DC`)
- **Author:** Serdar Metin
- **Paper:** *The Dynamic DRF Family: Rollback, Catch-up, and Precomputed Allocation*
- **Corpus Coordinates:** Batch 250 (`#1955`), `SW=19962`, `CN=18466`

## Summary of Verified Results

1. **Exact Rollback DDRF = Static DRF Equivalence (`03-iterative.tex`):**
   Pure-`Fraction` discrete water-filling simulation across multi-resource clusters ($m \in \{2,3,4\}$ resources, $n \in \{3,4,5\}$ users, and arbitrary initial allocations) proves that Rollback Dynamic DRF converges to the identical per-user task counts as fresh Static DRF under the same deterministic assignment tie-breaking order.
2. **Minimum Task-Stop Optimality:**
   Verifies across every tested rebalancing transition $\mathbf{k}^{\mathrm{init}} \to \mathbf{k}^*$ that the task stops performed by Rollback DDRF equal $\sum_i \max(0, k_i^{\mathrm{init}} - k_i^*)$, achieving the exact $L_1^-$ lower bound required to restore feasibility at $\mathbf{k}^*$.
3. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/DynamicDrfRollbackCatchup.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for `min`-rollback excess, catch-up conservation, lower-bound stop minimality, capacity slack, and dominant-share scaling.

## Verification

- Python (`python -W error verify_dynamic_drf_rollback_catchup.py`): zero-float exact rational & discrete water-filling verification.
- Lean 4.36.0 (`lean/DynamicDrfRollbackCatchup.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
