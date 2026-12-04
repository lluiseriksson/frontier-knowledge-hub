# StruggleTab: A Challenging Benchmark for Tabular Synthesis Models: Constructive Lean 4 Universal Tabular Synthesis Utility-Gap Bound proving positive synthesis gap `gap >= 1` with `sSynth + gap = sReal` guarantees `sSynth < sReal`

- **Original Paper:** Sonia Cromp, Satya Sai Srinath Namburi GNVV, Garv Pundir, Frederic Sala, [arXiv:2612.00511](https://arxiv.org/abs/2612.00511)
- **Date (UTC):** 2026-12-04T12:06:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5428a58f2d097372`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_struggletab_synth_gap.py`](src/verify_struggletab_synth_gap.py), [`lean/StruggletabSynthGap.lean`](lean/StruggletabSynthGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sonia Cromp, Satya Sai Srinath Namburi GNVV, Garv Pundir, Frederic Sala ([arXiv:2612.00511](https://arxiv.org/abs/2612.00511), *StruggleTab: A Challenging Benchmark for Tabular Synthesis Models*) study StruggleTab: A Challenging Benchmark for Tabular Synthesis Models.

## Our Verified Contribution

1. **Universal Tabular Synthesis Utility-Gap Bound proving positive synthesis gap `gap >= 1` with `sSynth + gap = sReal` guarantees `sSynth < sReal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StruggleTab Tabular Synthesis Utility-Gap Bound) (Python `0/0/0`, `5428a58f2d097372`):** exact-Q/integer verification.
