# Local LLMs for Analog Circuit Reasoning: Diagnosing and Mitigating a Composition Failure: Constructive Lean 4 Universal SPICE-reasoning decomposition proving total DC-reachability failure `eFact + eRule + eComp` vanishes IFF device-fact retrieval (`eFact = 0`), circuit-rule application (`eRule = 0`), and their composition (`eComp = 0`) all succeed

- **Original Paper:** Ahmet Efe, [arXiv:2612.02497](https://arxiv.org/abs/2612.02497)
- **Date (UTC):** 2026-12-04T07:16:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c4a533d98fae1707`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_analog_llm_comp.py`](src/verify_analog_llm_comp.py), [`lean/AnalogLlmComp.lean`](lean/AnalogLlmComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmet Efe ([arXiv:2612.02497](https://arxiv.org/abs/2612.02497), *Local LLMs for Analog Circuit Reasoning: Diagnosing and Mitigating a Composition Failure*) study Local LLMs for Analog Circuit Reasoning: Diagnosing and Mitigating a Composition Failure.

## Our Verified Contribution

1. **Universal SPICE-reasoning decomposition proving total DC-reachability failure `eFact + eRule + eComp` vanishes IFF device-fact retrieval (`eFact = 0`), circuit-rule application (`eRule = 0`), and their composition (`eComp = 0`) all succeed (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Analog-Circuit Local-LLM Fact-Rule-Composition Error Decomposition) (Python `0/0/0`, `c4a533d98fae1707`):** exact-Q/integer verification.
