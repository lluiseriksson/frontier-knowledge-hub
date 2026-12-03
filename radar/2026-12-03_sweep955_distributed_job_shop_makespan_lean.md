# Sweep #955 — Exact Solutions for the Distributed Job Shop Scheduling Problem: Constructive Lean 4 Universal 2-Job 2-Machine All-4-Bottleneck Makespan Bounds, 2-Factory Pigeonhole Load Bound & Zero-Axiom [] Johnson-Rule Ordering Kernel (`arXiv:2612.03178`)

- **Date (UTC):** 2026-12-03T11:43:42Z
- **Original author(s):** Huy Tuan Nguyen, Duc Nguyen Kim Trung, Khanh To Van ([arXiv:2612.03178](https://arxiv.org/abs/2612.03178))
- **Contribution:** `contributions/2026-12-03_distributed-job-shop-makespan-lean` (#925)
- **Verification:** Python `0/0/0` (`e4fbba23d2b6f564`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2-Machine 4-Bottleneck Makespan & 2-Factory Pigeonhole Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact scheduling lower bounds.
  - **Exhaustive 16-Assignment 4-Job 2-Factory DJSP Audit (`0/0/0`):** verifies exact optimum `OPT = 9 >= LB = 7`.
