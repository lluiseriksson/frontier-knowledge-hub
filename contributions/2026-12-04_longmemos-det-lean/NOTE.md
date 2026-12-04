# LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents: Constructive Lean 4 Universal Zero-LLM-Write Savings Bound proving that replacing `wLlm >= 1` LLM-write tokens per memory commit with `0` deterministic write tokens reduces total `(rRead + wLlm)` tokens to `rRead < rRead + wLlm` across any `k >= 1` turns (`k * rRead < k * (rRead + wLlm)`)

- **Original Paper:** Yi Wang, [arXiv:2612.04831](https://arxiv.org/abs/2612.04831)
- **Date (UTC):** 2026-12-04T18:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c45a22c72815adc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_longmemos_det.py`](src/verify_longmemos_det.py), [`lean/LongmemosDet.lean`](lean/LongmemosDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Wang ([arXiv:2612.04831](https://arxiv.org/abs/2612.04831), *LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents*) study LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents.

## Our Verified Contribution

1. **Universal Zero-LLM-Write Savings Bound proving that replacing `wLlm >= 1` LLM-write tokens per memory commit with `0` deterministic write tokens reduces total `(rRead + wLlm)` tokens to `rRead < rRead + wLlm` across any `k >= 1` turns (`k * rRead < k * (rRead + wLlm)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LongMemOS Zero-LLM-Write Deterministic Memory Cost-Elimination Bound) (Python `0/0/0`, `3c45a22c72815adc`):** exact-Q/integer verification.
