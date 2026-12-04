# Sweep #3924 — RIVET: Router-Informed, Verifier-Guided Expert Tailoring for MoE Self-Speculative Decoding: Constructive Lean 4 Universal MoE draft-efficiency bound proving activating fewer tailored experts per token (`kDraft < kFull`) strictly lowers cumulative expert evaluations across `1 <= T` drafted tokens (`T * kDraft < T * kFull`) (`arXiv:2612.01990`)

- **Date (UTC):** 2026-12-04T09:44:35Z
- **Original author(s):** Yunhao Wang, Hongyu Zhao, Zhenjia Mo, Zihao Qiu, Yong Zhao ([arXiv:2612.01990](https://arxiv.org/abs/2612.01990))
- **Contribution:** `contributions/2026-12-04_rivet-moe-spec-lean` (#3824)
- **Verification:** Python `0/0/0` (`694ee159fedd1354`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MoE draft-efficiency bound proving activating fewer tailored experts per token (`kDraft < kFull`) strictly lowers cumulative expert evaluations across `1 <= T` drafted tokens (`T * kDraft < T * kFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RIVET MoE Self-Speculative Decoding Active-Expert Compute Dominance) (`0/0/0`):** exact arithmetic audit (`694ee159fedd1354`).
