# STRAdi: Real-Time Violin Transcription for Score Following: Constructive Lean 4 Universal semitone-uniqueness theorem proving any vibrato-modulated pitch `p` within `(-50, +50)` cents of `100 * n` is strictly closer to `100 * n` than to either adjacent semitone `100 * (n ± 1)`

- **Original Paper:** Sein Lee, Jiyun Park, Juhan Nam, [arXiv:2612.01513](https://arxiv.org/abs/2612.01513)
- **Date (UTC):** 2026-12-04T02:34:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d296ef733051d6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stradi_violin_pitch.py`](src/verify_stradi_violin_pitch.py), [`lean/StradiViolinPitch.lean`](lean/StradiViolinPitch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sein Lee, Jiyun Park, Juhan Nam ([arXiv:2612.01513](https://arxiv.org/abs/2612.01513), *STRAdi: Real-Time Violin Transcription for Score Following*) study STRAdi: Real-Time Violin Transcription for Score Following.

## Our Verified Contribution

1. **Universal semitone-uniqueness theorem proving any vibrato-modulated pitch `p` within `(-50, +50)` cents of `100 * n` is strictly closer to `100 * n` than to either adjacent semitone `100 * (n ± 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STRAdi Violin Vibrato Sub-Half-Semitone Unique Pitch Snapping) (Python `0/0/0`, `0d296ef733051d6a`):** exact-Q/integer verification.
