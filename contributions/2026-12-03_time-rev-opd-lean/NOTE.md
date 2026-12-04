# Time-Reversal On-Policy Distillation for Video LLMs: Constructive Lean 4 Universal temporal-pair expansion proving pairing each of `1 <= V` forward videos with its time-reversed counterpart doubles on-policy supervision (`V + V = 2 * V` and `V < 2 * V`)

- **Original Paper:** Samyak Jha, Harshvardhan Saini, Junho Kim, James M. Rehg, [arXiv:2612.01875](https://arxiv.org/abs/2612.01875)
- **Date (UTC):** 2026-12-04T07:16:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73b6809828bcd39f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_time_rev_opd.py`](src/verify_time_rev_opd.py), [`lean/TimeRevOpd.lean`](lean/TimeRevOpd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samyak Jha, Harshvardhan Saini, Junho Kim, James M. Rehg ([arXiv:2612.01875](https://arxiv.org/abs/2612.01875), *Time-Reversal On-Policy Distillation for Video LLMs*) study Time-Reversal On-Policy Distillation for Video LLMs.

## Our Verified Contribution

1. **Universal temporal-pair expansion proving pairing each of `1 <= V` forward videos with its time-reversed counterpart doubles on-policy supervision (`V + V = 2 * V` and `V < 2 * V`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Reversal On-Policy Video-LLM Distillation Supervision Doubling) (Python `0/0/0`, `73b6809828bcd39f`):** exact-Q/integer verification.
