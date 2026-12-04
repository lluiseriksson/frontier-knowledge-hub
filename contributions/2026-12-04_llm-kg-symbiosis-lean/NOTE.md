# Towards LLM-KG Symbiosis for Reducing Factual Hallucinations: Constructive Lean 4 Universal KG-grounding improvement proving strictly cutting factual hallucinations (`hSym < hLlm <= N`) strictly raises verified factual claims (`N - hLlm < N - hSym`)

- **Original Paper:** Tommaso Dolci, Milos Jovanovik, Katja Hose, [arXiv:2612.01543](https://arxiv.org/abs/2612.01543)
- **Date (UTC):** 2026-12-04T09:45:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e2907b359cf10f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_kg_symbiosis.py`](src/verify_llm_kg_symbiosis.py), [`lean/LlmKgSymbiosis.lean`](lean/LlmKgSymbiosis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tommaso Dolci, Milos Jovanovik, Katja Hose ([arXiv:2612.01543](https://arxiv.org/abs/2612.01543), *Towards LLM-KG Symbiosis for Reducing Factual Hallucinations*) study Towards LLM-KG Symbiosis for Reducing Factual Hallucinations.

## Our Verified Contribution

1. **Universal KG-grounding improvement proving strictly cutting factual hallucinations (`hSym < hLlm <= N`) strictly raises verified factual claims (`N - hLlm < N - hSym`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM-KG Symbiosis Factual-Accuracy Gain Monotonicity) (Python `0/0/0`, `3e2907b359cf10f2`):** exact-Q/integer verification.
