# DEBISS-eval: Expert-Annotated Assessment of Brazilian Portuguese Debate Data for LLM Evaluation: Constructive Lean 4 Universal 3-criterion debate rubric bound proving capped logic, evidence, and rhetoric scores (`l, e, r <= m`) sum to `<= 3 * m` and strictly increase under any single-criterion improvement

- **Original Paper:** Klaywert Souza, Cláudio Campelo, [arXiv:2612.01856](https://arxiv.org/abs/2612.01856)
- **Date (UTC):** 2026-12-04T02:34:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca53cb4efb342ffb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_debiss_pt_rubric.py`](src/verify_debiss_pt_rubric.py), [`lean/DebissPtRubric.lean`](lean/DebissPtRubric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Klaywert Souza, Cláudio Campelo ([arXiv:2612.01856](https://arxiv.org/abs/2612.01856), *DEBISS-eval: Expert-Annotated Assessment of Brazilian Portuguese Debate Data for LLM Evaluation*) study DEBISS-eval: Expert-Annotated Assessment of Brazilian Portuguese Debate Data for LLM Evaluation.

## Our Verified Contribution

1. **Universal 3-criterion debate rubric bound proving capped logic, evidence, and rhetoric scores (`l, e, r <= m`) sum to `<= 3 * m` and strictly increase under any single-criterion improvement (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DEBISS-eval Brazilian Portuguese Debate 3-Criterion Rubric Enclosure) (Python `0/0/0`, `ca53cb4efb342ffb`):** exact-Q/integer verification.
