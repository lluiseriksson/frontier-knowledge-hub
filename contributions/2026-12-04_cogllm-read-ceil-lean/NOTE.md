# CogLLM: Predicting Human Reading Behavior Across Studies with Group-Level Reliability Ceilings: Constructive Lean 4 Universal Group-Level Reliability Ceiling Headroom Bound proving positive headroom `headroom >= 1` with `scoreModel + headroom = ceilGroup` implies `scoreModel < ceilGroup`

- **Original Paper:** Jhen-Ke Lin, [arXiv:2612.00486](https://arxiv.org/abs/2612.00486)
- **Date (UTC):** 2026-12-04T12:06:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0288a35e2dfc20f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cogllm_read_ceil.py`](src/verify_cogllm_read_ceil.py), [`lean/CogllmReadCeil.lean`](lean/CogllmReadCeil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jhen-Ke Lin ([arXiv:2612.00486](https://arxiv.org/abs/2612.00486), *CogLLM: Predicting Human Reading Behavior Across Studies with Group-Level Reliability Ceilings*) study CogLLM: Predicting Human Reading Behavior Across Studies with Group-Level Reliability Ceilings.

## Our Verified Contribution

1. **Universal Group-Level Reliability Ceiling Headroom Bound proving positive headroom `headroom >= 1` with `scoreModel + headroom = ceilGroup` implies `scoreModel < ceilGroup` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CogLLM Group-Level Reading Reliability Ceiling Bound) (Python `0/0/0`, `f0288a35e2dfc20f`):** exact-Q/integer verification.
