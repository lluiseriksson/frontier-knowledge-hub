# New sets of sequences with low PAPR and low time-domain cross-correlation using complete graph: Constructive Lean 4 Universal complete-graph edge recurrence proving expanding `K_n` (`1 <= n`) to `K_{n+1}` adds exact `n` new phase-sequence edges (`(n + 1) * n = n * (n - 1) + 2 * n`)

- **Original Paper:** Tao Yu, Xingyu Zheng, Yang Yang, Zhengchun Zhou, [arXiv:2612.00763](https://arxiv.org/abs/2612.00763)
- **Date (UTC):** 2026-12-04T12:05:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4be6bc9b9b6d6004`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_papr_complete_graph.py`](src/verify_papr_complete_graph.py), [`lean/PaprCompleteGraph.lean`](lean/PaprCompleteGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Yu, Xingyu Zheng, Yang Yang, Zhengchun Zhou ([arXiv:2612.00763](https://arxiv.org/abs/2612.00763), *New sets of sequences with low PAPR and low time-domain cross-correlation using complete graph*) study New sets of sequences with low PAPR and low time-domain cross-correlation using complete graph.

## Our Verified Contribution

1. **Universal complete-graph edge recurrence proving expanding `K_n` (`1 <= n`) to `K_{n+1}` adds exact `n` new phase-sequence edges (`(n + 1) * n = n * (n - 1) + 2 * n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Complete-Graph Low-PAPR Sequence Construction Edge-Count Recurrence) (Python `0/0/0`, `4be6bc9b9b6d6004`):** exact-Q/integer verification.
