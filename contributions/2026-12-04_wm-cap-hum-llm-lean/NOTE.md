# Architectural Limits on Working Memory Make LLMs More Human-Like: Constructive Lean 4 Universal Working-Memory Capacity Restriction proving positive masked context slots `nMask >= 1` under `wCap + nMask = wFull` enforces `wCap < wFull`

- **Original Paper:** Samuel Joseph Amouyal, Aya Meltzer-Asscher, Jonathan Berant, [arXiv:2612.04579](https://arxiv.org/abs/2612.04579)
- **Date (UTC):** 2026-12-04T18:58:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd7382c0713eafa0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wm_cap_hum_llm.py`](src/verify_wm_cap_hum_llm.py), [`lean/WmCapHumLlm.lean`](lean/WmCapHumLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Joseph Amouyal, Aya Meltzer-Asscher, Jonathan Berant ([arXiv:2612.04579](https://arxiv.org/abs/2612.04579), *Architectural Limits on Working Memory Make LLMs More Human-Like*) study Architectural Limits on Working Memory Make LLMs More Human-Like.

## Our Verified Contribution

1. **Universal Working-Memory Capacity Restriction proving positive masked context slots `nMask >= 1` under `wCap + nMask = wFull` enforces `wCap < wFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Architectural Working-Memory Bottleneck Window Compression Bound) (Python `0/0/0`, `dd7382c0713eafa0`):** exact-Q/integer verification.
