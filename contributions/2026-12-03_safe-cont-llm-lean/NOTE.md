# Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries: Constructive Lean 4 Universal runtime-contract criterion proving under `nComm + nAbort + nAmbig = N`, timeout/crash outcome ambiguity vanishes (`nAmbig = 0`) IFF every stateful tool call is resolvable as committed or aborted (`nComm + nAbort = N`)

- **Original Paper:** Zihao Wang, [arXiv:2612.02524](https://arxiv.org/abs/2612.02524)
- **Date (UTC):** 2026-12-04T07:16:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`171a5d8ba9b1afac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safe_cont_llm.py`](src/verify_safe_cont_llm.py), [`lean/SafeContLlm.lean`](lean/SafeContLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihao Wang ([arXiv:2612.02524](https://arxiv.org/abs/2612.02524), *Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries*) study Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries.

## Our Verified Contribution

1. **Universal runtime-contract criterion proving under `nComm + nAbort + nAmbig = N`, timeout/crash outcome ambiguity vanishes (`nAmbig = 0`) IFF every stateful tool call is resolvable as committed or aborted (`nComm + nAbort = N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM-Agent Safe-Continuation Tool-Contract Ambiguity-Free Equivalence) (Python `0/0/0`, `171a5d8ba9b1afac`):** exact-Q/integer verification.
