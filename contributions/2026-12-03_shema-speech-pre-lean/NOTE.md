# SHEMA: Learning to Listen with Temporal-Depth Prefixes for Frozen SpeechLLMs: Constructive Lean 4 Universal prefix-budget monotonicity proving adding depth-conditioned prefix tokens `p1 <= p2` across `L` frozen SpeechLLM layers scales lightweight prefix parameters monotonically (`L * p1 * d <= L * p2 * d`)

- **Original Paper:** Yunsu Kim, Eunil Park, [arXiv:2612.03229](https://arxiv.org/abs/2612.03229)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e62a2aa340dc2ced`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shema_speech_pre.py`](src/verify_shema_speech_pre.py), [`lean/ShemaSpeechPre.lean`](lean/ShemaSpeechPre.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunsu Kim, Eunil Park ([arXiv:2612.03229](https://arxiv.org/abs/2612.03229), *SHEMA: Learning to Listen with Temporal-Depth Prefixes for Frozen SpeechLLMs*) study SHEMA: Learning to Listen with Temporal-Depth Prefixes for Frozen SpeechLLMs.

## Our Verified Contribution

1. **Universal prefix-budget monotonicity proving adding depth-conditioned prefix tokens `p1 <= p2` across `L` frozen SpeechLLM layers scales lightweight prefix parameters monotonically (`L * p1 * d <= L * p2 * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SHEMA Temporal-Depth Prefix Scaling Identity for Frozen SpeechLLMs) (Python `0/0/0`, `e62a2aa340dc2ced`):** exact-Q/integer verification.
