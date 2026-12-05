# EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech: Constructive Lean 4 Universal Label-Free Training Budget proving `nLab <= nTot` manually labeled utterances and `nTot - nLab` label-free utterances conserve total training data `nLab + (nTot - nLab) = nTot`, achieving 100% label-free training (`nTot - nLab = nTot`) iff `nLab = 0`.

- **Original Paper:** Yiyang Chen, Tianze Xu, Aref Farhadipour, Sergio Burdisso, Pawel Cyrta, Volker Dellwo, Srikanth Madikeri, Ricard Marxer, Petr Motlicek, [arXiv:2612.05671](https://arxiv.org/abs/2612.05671)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1343f84478da756e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_emopilot_zstts.py`](src/verify_emopilot_zstts.py), [`lean/EmopilotZstts.lean`](lean/EmopilotZstts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiyang Chen, Tianze Xu, Aref Farhadipour, Sergio Burdisso, Pawel Cyrta, Volker Dellwo, Srikanth Madikeri, Ricard Marxer, Petr Motlicek ([arXiv:2612.05671](https://arxiv.org/abs/2612.05671), *EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech*) study EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech.

## Our Verified Contribution

1. **Universal Label-Free Training Budget proving `nLab <= nTot` manually labeled utterances and `nTot - nLab` label-free utterances conserve total training data `nLab + (nTot - nLab) = nTot`, achieving 100% label-free training (`nTot - nLab = nTot`) iff `nLab = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EmoPilot Zero-Shot TTS Label-Free Supervision Partition Identity) (Python `0/0/0`, `1343f84478da756e`):** exact-Q/integer verification.
