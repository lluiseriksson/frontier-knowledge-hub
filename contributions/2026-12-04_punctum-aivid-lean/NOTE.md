# Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection: Constructive Lean 4 Universal Selective-Token Video Reduction proving extracting `kEvid < nFull` salient evidence tokens per frame across `F >= 1` frames strictly shrinks total sequence budget `F * kEvid < F * nFull` by exact `F * (nFull - kEvid)`

- **Original Paper:** Haojin He, Hao Tan, Zichang Tan, Ajian Liu, Sergio Escalera, Jun Wan, [arXiv:2612.05684](https://arxiv.org/abs/2612.05684)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65cdc802ffce0084`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_punctum_aivid.py`](src/verify_punctum_aivid.py), [`lean/PunctumAivid.lean`](lean/PunctumAivid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haojin He, Hao Tan, Zichang Tan, Ajian Liu, Sergio Escalera, Jun Wan ([arXiv:2612.05684](https://arxiv.org/abs/2612.05684), *Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection*) study Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection.

## Our Verified Contribution

1. **Universal Selective-Token Video Reduction proving extracting `kEvid < nFull` salient evidence tokens per frame across `F >= 1` frames strictly shrinks total sequence budget `F * kEvid < F * nFull` by exact `F * (nFull - kEvid)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Punctum Selective Video-Evidence Token Extraction Savings) (Python `0/0/0`, `65cdc802ffce0084`):** exact-Q/integer verification.
