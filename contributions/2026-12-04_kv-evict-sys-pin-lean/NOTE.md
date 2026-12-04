# Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt: Constructive Lean 4 Universal shared-prefix pinning dominance proving pinning `1 <= lSys` shared system-prompt KV entries once across `2 <= A` concurrent agents strictly saves KV cache relative to per-agent duplication (`lSys + A * lUsr < A * (lSys + lUsr)`)

- **Original Paper:** Hriday Ampavatina, Magdalini Eirinaki, [arXiv:2612.00909](https://arxiv.org/abs/2612.00909)
- **Date (UTC):** 2026-12-04T12:05:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7661b7bbdfdf9f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kv_evict_sys_pin.py`](src/verify_kv_evict_sys_pin.py), [`lean/KvEvictSysPin.lean`](lean/KvEvictSysPin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hriday Ampavatina, Magdalini Eirinaki ([arXiv:2612.00909](https://arxiv.org/abs/2612.00909), *Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt*) study Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt.

## Our Verified Contribution

1. **Universal shared-prefix pinning dominance proving pinning `1 <= lSys` shared system-prompt KV entries once across `2 <= A` concurrent agents strictly saves KV cache relative to per-agent duplication (`lSys + A * lUsr < A * (lSys + lUsr)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Shared System-Prompt KV-Cache Pinning Memory Dominance) (Python `0/0/0`, `c7661b7bbdfdf9f0`):** exact-Q/integer verification.
