# Exploring Text-to-Speech as a Data Source for Speaker Diarization: Constructive Lean 4 Universal DER component monotonicity proving improving false alarm, missed speech, and confusion (`fa1 <= fa2`, `m1 <= m2`, `c1 <= c2`) lowers total DER identically (`fa1 + m1 + c1 <= fa2 + m2 + c2`) and vanishes iff all three are 0

- **Original Paper:** Sofia Kostandian, Tatiana Timofeeva, Ivan Medennikov, Taejin Park, Nikolay Karpov, Jagadeesh Balam, [arXiv:2612.01804](https://arxiv.org/abs/2612.01804)
- **Date (UTC):** 2026-12-04T02:34:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a42fac0335782eb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tts_diar_der_sum.py`](src/verify_tts_diar_der_sum.py), [`lean/TtsDiarDerSum.lean`](lean/TtsDiarDerSum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sofia Kostandian, Tatiana Timofeeva, Ivan Medennikov, Taejin Park, Nikolay Karpov, Jagadeesh Balam ([arXiv:2612.01804](https://arxiv.org/abs/2612.01804), *Exploring Text-to-Speech as a Data Source for Speaker Diarization*) study Exploring Text-to-Speech as a Data Source for Speaker Diarization.

## Our Verified Contribution

1. **Universal DER component monotonicity proving improving false alarm, missed speech, and confusion (`fa1 <= fa2`, `m1 <= m2`, `c1 <= c2`) lowers total DER identically (`fa1 + m1 + c1 <= fa2 + m2 + c2`) and vanishes iff all three are 0 (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Speaker Diarization Error Rate Additive Component Monotonicity) (Python `0/0/0`, `a42fac0335782eb5`):** exact-Q/integer verification.
