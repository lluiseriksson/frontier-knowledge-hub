# Speaker Separation via Audio Language Modeling: Constructive Lean 4 Universal two-speaker mixture invertibility proving exact separation of speaker 1 from an integer acoustic mixture `m = s1 + s2` uniquely recovers speaker 2 (`(s1 + s2) - s1 = s2` and `(s1 + s2) - s2 = s1`)

- **Original Paper:** Luca A. Lanzendörfer, Constantin Pinkl, Florian Grötschla, Roger Wattenhofer, [arXiv:2612.01470](https://arxiv.org/abs/2612.01470)
- **Date (UTC):** 2026-12-04T09:45:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1018565edf1ce8c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_speaker_sep_alm_mix.py`](src/verify_speaker_sep_alm_mix.py), [`lean/SpeakerSepAlmMix.lean`](lean/SpeakerSepAlmMix.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luca A. Lanzendörfer, Constantin Pinkl, Florian Grötschla, Roger Wattenhofer ([arXiv:2612.01470](https://arxiv.org/abs/2612.01470), *Speaker Separation via Audio Language Modeling*) study Speaker Separation via Audio Language Modeling.

## Our Verified Contribution

1. **Universal two-speaker mixture invertibility proving exact separation of speaker 1 from an integer acoustic mixture `m = s1 + s2` uniquely recovers speaker 2 (`(s1 + s2) - s1 = s2` and `(s1 + s2) - s2 = s1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Audio-LM Two-Speaker Additive-Mixture Separation Invertibility) (Python `0/0/0`, `1018565edf1ce8c7`):** exact-Q/integer verification.
