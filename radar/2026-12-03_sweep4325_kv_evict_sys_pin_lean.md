# Sweep #4325 — Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt: Constructive Lean 4 Universal shared-prefix pinning dominance proving pinning `1 <= lSys` shared system-prompt KV entries once across `2 <= A` concurrent agents strictly saves KV cache relative to per-agent duplication (`lSys + A * lUsr < A * (lSys + lUsr)`) (`arXiv:2612.00909`)

- **Date (UTC):** 2026-12-04T12:05:35Z
- **Original author(s):** Hriday Ampavatina, Magdalini Eirinaki ([arXiv:2612.00909](https://arxiv.org/abs/2612.00909))
- **Contribution:** `contributions/2026-12-04_kv-evict-sys-pin-lean` (#4222)
- **Verification:** Python `0/0/0` (`c7661b7bbdfdf9f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal shared-prefix pinning dominance proving pinning `1 <= lSys` shared system-prompt KV entries once across `2 <= A` concurrent agents strictly saves KV cache relative to per-agent duplication (`lSys + A * lUsr < A * (lSys + lUsr)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Shared System-Prompt KV-Cache Pinning Memory Dominance) (`0/0/0`):** exact arithmetic audit (`c7661b7bbdfdf9f0`).
