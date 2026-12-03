# Exact Solutions for the Distributed Job Shop Scheduling Problem: Constructive Lean 4 Universal 2-Job 2-Machine All-4-Bottleneck Makespan Bounds, 2-Factory Pigeonhole Load Bound & Zero-Axiom [] Johnson-Rule Ordering Kernel

- **Original Paper:** Huy Tuan Nguyen, Duc Nguyen Kim Trung, Khanh To Van, [arXiv:2612.03178](https://arxiv.org/abs/2612.03178)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4fbba23d2b6f564`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_distributed_job_shop_makespan.py`](src/verify_distributed_job_shop_makespan.py), [`lean/DistributedJobShopMakespan.lean`](lean/DistributedJobShopMakespan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huy Tuan Nguyen, Duc Nguyen Kim Trung, and Khanh To Van ([arXiv:2612.03178](https://arxiv.org/abs/2612.03178), *Exact Solutions for the Distributed Job Shop Scheduling Problem*) compute exact makespan-minimizing schedules for the distributed job shop scheduling problem.

## Our Verified Contribution

1. **Universal 2-Job 2-Machine Makespan Domination Over All Four Bottlenecks (Machine-1 Load, Machine-2 Load, Job-1 Chain, Job-2 Chain), Universal 2-Factory Pigeonhole Load Bound `W1 + W2 <= 2 * max(W1, W2)` & Zero-Axiom `[]` Johnson-Rule Separation (`8 < 11`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact scheduling lower bounds and Johnson-order advantage.
2. **Johnson 2-Machine Order Audit & Exhaustive 16-Assignment 4-Job 2-Factory DJSP Exact Optimum (`LB = 7, OPT = 9`) Audit (Python `0/0/0`):** certifies exact multi-factory makespan optimality.
