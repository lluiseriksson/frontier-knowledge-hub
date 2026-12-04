# Sweep #5101 — CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning: Constructive Lean 4 Universal Top-k Experience-Retrieval Bound proving selecting `kRet` context-matched executions while pruning `kSkip >= 1` irrelevant traces (`kRet + kSkip = nBank`) strictly shrinks planning prompt tokens `kRet * tTrace < nBank * tTrace` for `tTrace >= 1` (`arXiv:2612.05148`)

- **Date (UTC):** 2026-12-04T19:00:21Z
- **Original author(s):** Wei Wang, Lei Jia, Yang Luo, Jingyu Sun, Wentao Bu, EreJin, Guang Dai, Jingdong Wang, Mengmeng Wang ([arXiv:2612.05148](https://arxiv.org/abs/2612.05148))
- **Contribution:** `contributions/2026-12-04_care-vla-ret-lean` (#4955)
- **Verification:** Python `0/0/0` (`b9556fe7a01ae2cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Top-k Experience-Retrieval Bound proving selecting `kRet` context-matched executions while pruning `kSkip >= 1` irrelevant traces (`kRet + kSkip = nBank`) strictly shrinks planning prompt tokens `kRet * tTrace < nBank * tTrace` for `tTrace >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CARE-VLA Context-Aware Experience-Retrieval Top-k Memory-Budget Bound) (`0/0/0`):** exact arithmetic audit (`b9556fe7a01ae2cf`).
