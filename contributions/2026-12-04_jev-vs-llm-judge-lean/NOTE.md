# Evaluating Jev-Style Decision Models Against LLM Judges for Data Selection: Constructive Lean 4 Universal data-selection throughput dominance proving scoring `1 <= N` candidate records with a cheaper decision model (`cJev < cLlm`) strictly cuts total curation cost (`N * cJev < N * cLlm`)

- **Original Paper:** Lovedeep Gondara, Jekaterina Novikova, Sagarika Suresh, Jack Ji, Jithin Pradeep, [arXiv:2612.01182](https://arxiv.org/abs/2612.01182)
- **Date (UTC):** 2026-12-04T09:45:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6fdb653af98b5771`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jev_vs_llm_judge.py`](src/verify_jev_vs_llm_judge.py), [`lean/JevVsLlmJudge.lean`](lean/JevVsLlmJudge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lovedeep Gondara, Jekaterina Novikova, Sagarika Suresh, Jack Ji, Jithin Pradeep ([arXiv:2612.01182](https://arxiv.org/abs/2612.01182), *Evaluating Jev-Style Decision Models Against LLM Judges for Data Selection*) study Evaluating Jev-Style Decision Models Against LLM Judges for Data Selection.

## Our Verified Contribution

1. **Universal data-selection throughput dominance proving scoring `1 <= N` candidate records with a cheaper decision model (`cJev < cLlm`) strictly cuts total curation cost (`N * cJev < N * cLlm`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Jev-Style Decision-Model vs LLM-Judge Data-Selection Cost Dominance) (Python `0/0/0`, `6fdb653af98b5771`):** exact-Q/integer verification.
