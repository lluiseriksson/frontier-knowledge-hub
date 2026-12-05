# Observing biases and the quest for the disc mass: bulk properties of protostellar discs from the 3mm and 7mm continuum: Constructive Lean 4 Universal Optical-Depth Mass-Bias Gap proving optically-thin continuum mass estimate `1 <= mApp` strictly below true disc dust mass `mTrue` (`mApp < mTrue`) misses hidden optically-thick mass `1 ≤ mTrue - mApp`, `mTrue - mApp < mTrue`, and `(mTrue - mApp) + mApp = mTrue`.

- **Original Paper:** G. Columba, L. Testi, U. Lebreuilly et al., [arXiv:2611.40876](https://arxiv.org/abs/2611.40876)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`314ea25ec9b50341`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disc_3mm_7mm.py`](src/verify_disc_3mm_7mm.py), [`lean/Disc3mm7mm.lean`](lean/Disc3mm7mm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

G. Columba, L. Testi, U. Lebreuilly et al. ([arXiv:2611.40876](https://arxiv.org/abs/2611.40876), *Observing biases and the quest for the disc mass: bulk properties of protostellar discs from the 3mm and 7mm continuum*) study Observing biases and the quest for the disc mass: bulk properties of protostellar discs from the 3mm and 7mm continuum.

## Our Verified Contribution

1. **Universal Optical-Depth Mass-Bias Gap proving optically-thin continuum mass estimate `1 <= mApp` strictly below true disc dust mass `mTrue` (`mApp < mTrue`) misses hidden optically-thick mass `1 ≤ mTrue - mApp`, `mTrue - mApp < mTrue`, and `(mTrue - mApp) + mApp = mTrue`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Protostellar 3mm/7mm Continuum Optical-Depth Dust-Mass Underestimation Bound) (Python `0/0/0`, `314ea25ec9b50341`):** exact-Q/integer verification.
