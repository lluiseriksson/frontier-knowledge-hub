# Sweep #3346 — Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries: Constructive Lean 4 Universal runtime-contract criterion proving under `nComm + nAbort + nAmbig = N`, timeout/crash outcome ambiguity vanishes (`nAmbig = 0`) IFF every stateful tool call is resolvable as committed or aborted (`nComm + nAbort = N`) (`arXiv:2612.02524`)

- **Date (UTC):** 2026-12-04T07:16:40Z
- **Original author(s):** Zihao Wang ([arXiv:2612.02524](https://arxiv.org/abs/2612.02524))
- **Contribution:** `contributions/2026-12-03_safe-cont-llm-lean` (#3245)
- **Verification:** Python `0/0/0` (`171a5d8ba9b1afac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal runtime-contract criterion proving under `nComm + nAbort + nAmbig = N`, timeout/crash outcome ambiguity vanishes (`nAmbig = 0`) IFF every stateful tool call is resolvable as committed or aborted (`nComm + nAbort = N`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM-Agent Safe-Continuation Tool-Contract Ambiguity-Free Equivalence) (`0/0/0`):** exact arithmetic audit (`171a5d8ba9b1afac`).
