# Sweep #3279 — Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models: Constructive Lean 4 Universal loss-masking conservation proving splitting a distilled chat sequence `T = tPrompt + tResp` into loss-masked user prompt and teacher-regenerated targets leaves exact `T - tPrompt = tResp` supervised tokens (`arXiv:2612.02822`)

- **Date (UTC):** 2026-12-04T04:51:36Z
- **Original author(s):** Zhongliang Guo, Yan Lin, Shuxin Li, Daizong Liu, Chun Pong Lau ([arXiv:2612.02822](https://arxiv.org/abs/2612.02822))
- **Contribution:** `contributions/2026-12-03_teacher-replay-lean` (#3188)
- **Verification:** Python `0/0/0` (`b2bc10f44840b9d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal loss-masking conservation proving splitting a distilled chat sequence `T = tPrompt + tResp` into loss-masked user prompt and teacher-regenerated targets leaves exact `T - tPrompt = tResp` supervised tokens (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Teacher-Replay Distillation Masked-Prompt Token Conservation) (`0/0/0`):** exact arithmetic audit (`b2bc10f44840b9d2`).
