# Cycle #2085 — Synthesized Dataset-Specific Index Lower-Bound Hoare Contract (`arXiv:2612.11649`)

- **Paper:** Geoffrey X. Yu, Ryan Marcus, Tim Kraska, *The Case for Synthesizing Dataset-Specific Indexes*, [`arXiv:2612.11649`](https://arxiv.org/abs/2612.11649) (`cs.DB`).
- **Verification scripts:**
  - Zero-float exact integer verifier: [`verify_learned_index_lower_bound_contract.py`](./verify_learned_index_lower_bound_contract.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LearnedIndexLowerBoundContract.lean`](./lean/LearnedIndexLowerBoundContract.lean)

## Verified Core Results
1. **Binary-Search Lower-Bound Postcondition (`eqn:bound`, `eqn:lower-bound-pre-post`):** Exact combinatorial verification that under `Sorted(A)` (`0 <= i < j < |A| -> A[i] <= A[j]`), `CorrectLB(A, k, p)` uniquely certifies `0 <= p <= |A|`, `(p = 0 \/ A[p-1] < k)`, and `(p = |A| \/ k <= A[p])` across duplicate-containing sorted arrays and out-of-range keys.
