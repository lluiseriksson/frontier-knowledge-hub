# UTMOST: A Multi-Task Model for Assessing Emotional Speech Synthesis: Constructive Lean 4 Universal multi-task speech-MOS ceiling proving three bounded emotional-speech quality scores (`s1 <= U`, `s2 <= U`, `s3 <= U`) sum to at most `3 * U` (`s1 + s2 + s3 <= 3 * U`)

- **Original Paper:** Joonyong Park, Hounsu Kim, Yoonjeong Park, Ryota Kawamatsu, Wataru Nakata, Yuki Saito, [arXiv:2612.00824](https://arxiv.org/abs/2612.00824)
- **Date (UTC):** 2026-12-04T12:05:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41640b509a20a856`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_utmost_emo_speech.py`](src/verify_utmost_emo_speech.py), [`lean/UtmostEmoSpeech.lean`](lean/UtmostEmoSpeech.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joonyong Park, Hounsu Kim, Yoonjeong Park, Ryota Kawamatsu, Wataru Nakata, Yuki Saito ([arXiv:2612.00824](https://arxiv.org/abs/2612.00824), *UTMOST: A Multi-Task Model for Assessing Emotional Speech Synthesis*) study UTMOST: A Multi-Task Model for Assessing Emotional Speech Synthesis.

## Our Verified Contribution

1. **Universal multi-task speech-MOS ceiling proving three bounded emotional-speech quality scores (`s1 <= U`, `s2 <= U`, `s3 <= U`) sum to at most `3 * U` (`s1 + s2 + s3 <= 3 * U`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UTMOST Multi-Task Emotional-Speech Tri-Metric Ceiling Bound) (Python `0/0/0`, `41640b509a20a856`):** exact-Q/integer verification.
