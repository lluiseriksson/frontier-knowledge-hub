# When the Trace Is the Memory: Revising Stale Visual Reasoning Without Forgetting: Constructive Lean 4 Universal zero-forgetting trace revision proving correcting `d <= s` stale reasoning steps into verified memory entries preserves total reasoning trace length (`(v + d) + (s - d) = v + s`)

- **Original Paper:** Zhongxing Zhang, Emily K. Vraga, Jisu Huh, Jaideep Srivastava, [arXiv:2612.00772](https://arxiv.org/abs/2612.00772)
- **Date (UTC):** 2026-12-04T12:05:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`345650afcd25a1e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trace_mem_revise.py`](src/verify_trace_mem_revise.py), [`lean/TraceMemRevise.lean`](lean/TraceMemRevise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhongxing Zhang, Emily K. Vraga, Jisu Huh, Jaideep Srivastava ([arXiv:2612.00772](https://arxiv.org/abs/2612.00772), *When the Trace Is the Memory: Revising Stale Visual Reasoning Without Forgetting*) study When the Trace Is the Memory: Revising Stale Visual Reasoning Without Forgetting.

## Our Verified Contribution

1. **Universal zero-forgetting trace revision proving correcting `d <= s` stale reasoning steps into verified memory entries preserves total reasoning trace length (`(v + d) + (s - d) = v + s`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trace-as-Memory Stale Visual-Reasoning Surgical Revision Conservation) (Python `0/0/0`, `345650afcd25a1e7`):** exact-Q/integer verification.
