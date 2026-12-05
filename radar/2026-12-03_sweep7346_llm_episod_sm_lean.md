# Sweep #7346 — Statistical mechanics of episodic memory in LLMs: Constructive Lean 4 Universal Episodic-Recall Partition proving partitioning `tot` stored context episodes into accurately recalled memories `nRet` and interference-corrupted episodes `1 <= nFor` (`nRet + nFor = tot`) satisfies `nRet < tot` and `tot - nRet = nFor`. (`arXiv:2611.36995`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Huck Stepanyants, Xu Pan, Daniel Lee et al. ([arXiv:2611.36995](https://arxiv.org/abs/2611.36995))
- **Contribution:** `contributions/2026-12-04_llm-episod-sm-lean` (#7084)
- **Verification:** Python `0/0/0` (`892e4361d1f6e45a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Episodic-Recall Partition proving partitioning `tot` stored context episodes into accurately recalled memories `nRet` and interference-corrupted episodes `1 <= nFor` (`nRet + nFor = tot`) satisfies `nRet < tot` and `tot - nRet = nFor`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM Episodic-Memory Statistical-Mechanics Retrieved-vs-Interfered Capacity Split) (`0/0/0`):** exact arithmetic audit (`892e4361d1f6e45a`).
