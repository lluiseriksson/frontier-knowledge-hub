# SF-DST: Adapting Vision-Language Models for Anomaly Detection via Asymmetric Modulation and A-LoRA: Constructive Lean 4 Universal low-rank adapter dominance proving whenever rank `r` satisfies `2 * r < d` for non-zero hidden width `1 <= d`, A-LoRA parameters `2 * r * d` are strictly fewer than full fine-tuning `d * d` (`2 * r * d < d * d`)

- **Original Paper:** Zhipeng Wang, Xiaofei Li, Dong Zhao, Yonghong Song, [arXiv:2612.01552](https://arxiv.org/abs/2612.01552)
- **Date (UTC):** 2026-12-04T09:45:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa553371fcef695a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sfdst_alora_rank.py`](src/verify_sfdst_alora_rank.py), [`lean/SfdstAloraRank.lean`](lean/SfdstAloraRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhipeng Wang, Xiaofei Li, Dong Zhao, Yonghong Song ([arXiv:2612.01552](https://arxiv.org/abs/2612.01552), *SF-DST: Adapting Vision-Language Models for Anomaly Detection via Asymmetric Modulation and A-LoRA*) study SF-DST: Adapting Vision-Language Models for Anomaly Detection via Asymmetric Modulation and A-LoRA.

## Our Verified Contribution

1. **Universal low-rank adapter dominance proving whenever rank `r` satisfies `2 * r < d` for non-zero hidden width `1 <= d`, A-LoRA parameters `2 * r * d` are strictly fewer than full fine-tuning `d * d` (`2 * r * d < d * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SF-DST Asymmetric-Modulation A-LoRA Low-Rank Parameter Dominance) (Python `0/0/0`, `aa553371fcef695a`):** exact-Q/integer verification.
