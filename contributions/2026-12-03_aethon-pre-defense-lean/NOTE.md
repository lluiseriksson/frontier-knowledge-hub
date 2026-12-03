# AETHON: Deterministic Pre-Inference Defense for LLM Prompt Injection: Constructive Lean 4 Universal Pre-Inference Rule-Union Monotonicity, Idempotency & Short-Circuit Latency Savings

- **Original Paper:** Leonardo Bruscagini de Lima, Jorge Valverde-Rebaza, Alexandre de Barros Barreto, Yuzo Iano, [arXiv:2612.02318](https://arxiv.org/abs/2612.02318)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`447f2fe868d3a441`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_aethon_pre_defense.py`](src/verify_aethon_pre_defense.py), [`lean/AethonPreDefense.lean`](lean/AethonPreDefense.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonardo Bruscagini de Lima, Jorge Valverde-Rebaza, Alexandre de Barros Barreto, Yuzo Iano ([arXiv:2612.02318](https://arxiv.org/abs/2612.02318), *AETHON: Deterministic Pre-Inference Defense for LLM Prompt Injection*) propose a deterministic model-agnostic pre-inference defense blocking prompt injections before invoking the LLM.

## Our Verified Contribution

1. **Universal Pre-Inference Rule-Union Monotonicity, Idempotency & Short-Circuit Latency Savings (Lean 4 `4/4`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Multi-Rule Monotonicity & LLM-Skip Savings Audit (Python `0/0/0`, `447f2fe868d3a441`):** exact-Q/integer verification.
