# Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models: Constructive Lean 4 Universal loss-masking conservation proving splitting a distilled chat sequence `T = tPrompt + tResp` into loss-masked user prompt and teacher-regenerated targets leaves exact `T - tPrompt = tResp` supervised tokens

- **Original Paper:** Zhongliang Guo, Yan Lin, Shuxin Li, Daizong Liu, Chun Pong Lau, [arXiv:2612.02822](https://arxiv.org/abs/2612.02822)
- **Date (UTC):** 2026-12-04T04:51:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2bc10f44840b9d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_teacher_replay.py`](src/verify_teacher_replay.py), [`lean/TeacherReplay.lean`](lean/TeacherReplay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhongliang Guo, Yan Lin, Shuxin Li, Daizong Liu, Chun Pong Lau ([arXiv:2612.02822](https://arxiv.org/abs/2612.02822), *Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models*) study Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models.

## Our Verified Contribution

1. **Universal loss-masking conservation proving splitting a distilled chat sequence `T = tPrompt + tResp` into loss-masked user prompt and teacher-regenerated targets leaves exact `T - tPrompt = tResp` supervised tokens (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Teacher-Replay Distillation Masked-Prompt Token Conservation) (Python `0/0/0`, `b2bc10f44840b9d2`):** exact-Q/integer verification.
