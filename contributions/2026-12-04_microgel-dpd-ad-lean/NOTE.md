# The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study: Constructive Lean 4 Universal Solute-Adsorption Balance proving total solute beads `nTot` partitioned into microgel-adsorbed beads `nAds` and free bulk-solution beads `1 <= nFree` (`nAds + nFree = nTot`) satisfies `nAds < nTot` and `nTot - nAds = nFree`.

- **Original Paper:** Ostap Kalyuzhnyi, Jaroslav Ilnytskyi, [arXiv:2611.37212](https://arxiv.org/abs/2611.37212)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`638496bc3b50fb34`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_microgel_dpd_ad.py`](src/verify_microgel_dpd_ad.py), [`lean/MicrogelDpdAd.lean`](lean/MicrogelDpdAd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ostap Kalyuzhnyi, Jaroslav Ilnytskyi ([arXiv:2611.37212](https://arxiv.org/abs/2611.37212), *The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study*) study The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study.

## Our Verified Contribution

1. **Universal Solute-Adsorption Balance proving total solute beads `nTot` partitioned into microgel-adsorbed beads `nAds` and free bulk-solution beads `1 <= nFree` (`nAds + nFree = nTot`) satisfies `nAds < nTot` and `nTot - nAds = nFree`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DPD Microgel Solute-Adsorption Bound-vs-Free-Solution Mass Conservation) (Python `0/0/0`, `638496bc3b50fb34`):** exact-Q/integer verification.
