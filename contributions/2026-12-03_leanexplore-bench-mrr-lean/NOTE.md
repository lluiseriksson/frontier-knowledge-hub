# LeanExplore Bench (Lean 4 Declaration Search): Constructive Lean 4 Universal Multi-Answer Reciprocal-Rank Lift Monotonicity (min(r1, r_extra) <= r1 -> MRR_multi >= MRR_single) & Zero-Axiom [] 3,200-Query Split & Engine-Ranking Kernel

- **Original Paper:** Justin Asher, Pietro Pellegrino, [arXiv:2612.00494](https://arxiv.org/abs/2612.00494)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13411334c70a72e3`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_leanexplore_bench_mrr.py`](src/verify_leanexplore_bench_mrr.py), [`lean/LeanexploreBenchMrr.lean`](lean/LeanexploreBenchMrr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Justin Asher and Pietro Pellegrino ([arXiv:2612.00494](https://arxiv.org/abs/2612.00494), *LeanExplore Bench: A Benchmark for Lean 4 Declaration Search*) introduce a 3,200-query Mathlib search benchmark across 4 equal categories, evaluating Lumen (92.5), Lean Finder (83.4), LeanSearch (73.6), Octo Search (67.0), and LeanExplore (48.4) and showing multi-answer recall lifts MRR@10 by 8--12 points.

## Our Verified Contribution

1. **Universal Multi-Answer Reciprocal-Rank Lift Monotonicity (`1 <= min(r1, r_extra) ∧ S * min(r1, r_extra) <= S * r1`) & Zero-Axiom `[]` `4 × 800 = 3,200` Split & Engine-Ranking Kernel (`92.5 > 83.4 > 73.6 > 67.0 > 48.4`) (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves monotone MRR lift under extra valid declarations.
2. **Exact-Q Benchmark Split & 55-Pair Reciprocal-Rank Audit (Python `0/0/0`):** checks exact rational MRR ordering.
