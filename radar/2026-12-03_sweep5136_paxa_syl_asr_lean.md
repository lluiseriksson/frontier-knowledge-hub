# Sweep #5136 — Paxa PoopeyASR: A Syllable-Rate Speech Recognizer for Thai and English: Constructive Lean 4 Universal Syllable-Rate Sequence Compression proving operating at syllable rate `nSyl >= 1` vs `r >= 2` times denser frame rate `nFr = r * nSyl` strictly cuts both sequence length `nSyl < nFr` and quadratic attention `nSyl * nSyl < nFr * nFr` (`arXiv:2612.05198`)

- **Date (UTC):** 2026-12-04T19:00:31Z
- **Original author(s):** Pakorn Nathong (Paxa Labs), Phatrasek Jirabovonvisut (Paxa Labs), Chompakorn Chaksangchaichot (VISAI AI) ([arXiv:2612.05198](https://arxiv.org/abs/2612.05198))
- **Contribution:** `contributions/2026-12-04_paxa-syl-asr-lean` (#4990)
- **Verification:** Python `0/0/0` (`aeeffa5219b5d504`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Syllable-Rate Sequence Compression proving operating at syllable rate `nSyl >= 1` vs `r >= 2` times denser frame rate `nFr = r * nSyl` strictly cuts both sequence length `nSyl < nFr` and quadratic attention `nSyl * nSyl < nFr * nFr` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Paxa PoopeyASR Syllable-Rate Acoustic Downsampling Token-Reduction Bound) (`0/0/0`):** exact arithmetic audit (`aeeffa5219b5d504`).
