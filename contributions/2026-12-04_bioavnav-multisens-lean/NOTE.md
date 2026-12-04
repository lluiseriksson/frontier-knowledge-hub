# BioAVNav: Emulating Biological Multisensory Integration in a Hierarchical Framework for Audio-Visual Navigation: Constructive Lean 4 Universal Bayes-optimal multisensory precision gain proving combining strictly positive visual precision `1 <= pVis` and auditory precision `1 <= pAud` yields combined precision strictly beating both individual senses (`pVis < pVis + pAud` and `pAud < pVis + pAud`)

- **Original Paper:** Hanyu Liu, Guoxuan Chi, Yuchong Gao, Danyang Li, Zheng Yang, [arXiv:2612.01439](https://arxiv.org/abs/2612.01439)
- **Date (UTC):** 2026-12-04T09:45:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f73b29749f256f26`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bioavnav_multisens.py`](src/verify_bioavnav_multisens.py), [`lean/BioavnavMultisens.lean`](lean/BioavnavMultisens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanyu Liu, Guoxuan Chi, Yuchong Gao, Danyang Li, Zheng Yang ([arXiv:2612.01439](https://arxiv.org/abs/2612.01439), *BioAVNav: Emulating Biological Multisensory Integration in a Hierarchical Framework for Audio-Visual Navigation*) study BioAVNav: Emulating Biological Multisensory Integration in a Hierarchical Framework for Audio-Visual Navigation.

## Our Verified Contribution

1. **Universal Bayes-optimal multisensory precision gain proving combining strictly positive visual precision `1 <= pVis` and auditory precision `1 <= pAud` yields combined precision strictly beating both individual senses (`pVis < pVis + pAud` and `pAud < pVis + pAud`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BioAVNav Biological Multisensory Precision-Gain Dominance) (Python `0/0/0`, `f73b29749f256f26`):** exact-Q/integer verification.
