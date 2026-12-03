# Sweep #924 — Distributed Proportionate Flow-Shop Makespan: Constructive Lean 4 Universal 2-Job 2-Machine Order-Invariance C_max = p_1 + p_2 + max(p_1, p_2), Distributed Load Lower Bound & Zero-Axiom [] Multi-Factory Kernel (`arXiv:2612.02642`)

- **Date (UTC):** 2026-12-03T11:43:38Z
- **Original author(s):** Dvir Shabtay, Baruch Mor, Gur Mosheiov ([arXiv:2612.02642](https://arxiv.org/abs/2612.02642))
- **Contribution:** `contributions/2026-12-03_proportionate-flow-shop-makespan-lean` (#894)
- **Verification:** Python `0/0/0` (`9457ed3b3f0ea4f6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Proportionate Flow-Shop Order-Invariance & Multi-Factory Load Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact `sum p + (m-1) max p` makespan law.
  - **All-Permutation `S_4` & Distributed 2-Factory LPT Audit (`0/0/0`):** verifies exact single-factory invariance and multi-factory scheduling.
