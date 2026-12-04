# Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English: Constructive Lean 4 Universal Syllable-Rate Sequence Compression proving operating at syllable rate `nSyl >= 1` vs `r >= 2` times denser frame rate `nFr = r * nSyl` strictly cuts both sequence length `nSyl < nFr` and quadratic attention `nSyl * nSyl < nFr * nFr`

- **Original Paper:** Pakorn Nathong (Paxa Labs), Phatrasek Jirabovonvisut (Paxa Labs), Chompakorn Chaksangchaichot (VISAI AI), [arXiv:2612.05198](https://arxiv.org/abs/2612.05198)
- **Date (UTC):** 2026-12-04T19:00:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aeeffa5219b5d504`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_paxa_syl_asr.py`](src/verify_paxa_syl_asr.py), [`lean/PaxaSylAsr.lean`](lean/PaxaSylAsr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pakorn Nathong (Paxa Labs), Phatrasek Jirabovonvisut (Paxa Labs), Chompakorn Chaksangchaichot (VISAI AI) ([arXiv:2612.05198](https://arxiv.org/abs/2612.05198), *Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English*) study Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English.

## Our Verified Contribution

1. **Universal Syllable-Rate Sequence Compression proving operating at syllable rate `nSyl >= 1` vs `r >= 2` times denser frame rate `nFr = r * nSyl` strictly cuts both sequence length `nSyl < nFr` and quadratic attention `nSyl * nSyl < nFr * nFr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Paxa PoopeyASR Syllable-Rate Acoustic Downsampling Token-Reduction Bound) (Python `0/0/0`, `aeeffa5219b5d504`):** exact-Q/integer verification.
