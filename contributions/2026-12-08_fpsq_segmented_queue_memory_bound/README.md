# Cycle #2018 — FPSQ Segmented Queue Memory Bound & Two-Level Index Progress (`arXiv:2612.11697`)

- **Paper:** Xi Wang, Ruslan Nikolaev, *FPSQ: Flexible and Performant Segmented Queues with Lock-Free and Wait-Free Progress and Two-Level Index Access*, [`arXiv:2612.11697`](https://arxiv.org/abs/2612.11697) (`cs.DC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_fpsq_segmented_queue_memory_bound.py`](./verify_fpsq_segmented_queue_memory_bound.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/FpsqSegmentedQueueMemoryBound.lean`](./lean/FpsqSegmentedQueueMemoryBound.lean)

## Verified Core Results
1. **Exact Memory Bound Comparison (Theorem 3, `prove.tex`):** With capacity $N$ and index block size $B = \mathrm{BSIZE}$, FPSQ uses $(4 + 4/B)N$ slots ($2N$ for `aq`, $N$ for `val`, $N$ for `ibuf`, $2N/B$ each for `abiq` and `fbiq`), matching SCQD's $5N$ exactly at $B=4$, strictly beating SCQD for all $B \ge 5$ (approaching $4N$), and avoiding LCRQ/LPRQ's $R(N-1)$ premature-node finalization blowup.
2. **Minimum Index Block Queue Size Condition (`prove.tex`):** Verifies the starvation-freedom invariant $|\mathrm{ibq}| \ge k \cdot M$ across $k$ concurrent threads holding at most $M$ local index blocks each, ensuring at least one full index block remains globally acquirable.
