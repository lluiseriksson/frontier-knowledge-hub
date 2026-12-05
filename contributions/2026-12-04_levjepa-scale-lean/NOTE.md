# Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning: Constructive Lean 4 Universal JEPA Masking Compute Reduction proving encoding only `vVis < nTot` unmasked patches across `B >= 1` batch frames strictly reduces encoder tokens `B * vVis < B * nTot` by exact masked tokens `B * (nTot - vVis)`

- **Original Paper:** Andy Zeyi Liu, Hoaran Sun, Yagiz Devre, Lukas Kuhn, Michael Li, Lucas Maes, Lucas Baker, Randall Balestriero, John Sous, [arXiv:2612.06223](https://arxiv.org/abs/2612.06223)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d10a79f09198fdcb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_levjepa_scale.py`](src/verify_levjepa_scale.py), [`lean/LevjepaScale.lean`](lean/LevjepaScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andy Zeyi Liu, Hoaran Sun, Yagiz Devre, Lukas Kuhn, Michael Li, Lucas Maes, Lucas Baker, Randall Balestriero, John Sous ([arXiv:2612.06223](https://arxiv.org/abs/2612.06223), *Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning*) study Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning.

## Our Verified Contribution

1. **Universal JEPA Masking Compute Reduction proving encoding only `vVis < nTot` unmasked patches across `B >= 1` batch frames strictly reduces encoder tokens `B * vVis < B * nTot` by exact masked tokens `B * (nTot - vVis)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LeVJEPA Masked-Patch Pretraining Visible-Token Encoder Compute Savings) (Python `0/0/0`, `d10a79f09198fdcb`):** exact-Q/integer verification.
