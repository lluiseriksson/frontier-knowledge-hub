# Suppression of hepatic blood signal for high-resolution multifrequency MR elastography of the liver: Constructive Lean 4 Universal Parenchyma-Vessel Contrast Lift proving suppressing hepatic blood signal `sSup < sRaw < sPar` strictly boosts parenchyma-blood contrast `(sPar - sRaw) < (sPar - sSup)` by exact gain `(sPar - sRaw) + (sRaw - sSup) = sPar - sSup`.

- **Original Paper:** Yanglei Wu, Hossein S. Aghamiry, Jakob Schattenfroh, Carsten Warmuth, Yikun Wang, Lynn Savic, Rolf Reiter, Jing Guo, Ingolf Sack, [arXiv:2612.05822](https://arxiv.org/abs/2612.05822)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf89374df96960da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_liver_mre_blood.py`](src/verify_liver_mre_blood.py), [`lean/LiverMreBlood.lean`](lean/LiverMreBlood.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanglei Wu, Hossein S. Aghamiry, Jakob Schattenfroh, Carsten Warmuth, Yikun Wang, Lynn Savic, Rolf Reiter, Jing Guo, Ingolf Sack ([arXiv:2612.05822](https://arxiv.org/abs/2612.05822), *Suppression of hepatic blood signal for high-resolution multifrequency MR elastography of the liver*) study Suppression of hepatic blood signal for high-resolution multifrequency MR elastography of the liver.

## Our Verified Contribution

1. **Universal Parenchyma-Vessel Contrast Lift proving suppressing hepatic blood signal `sSup < sRaw < sPar` strictly boosts parenchyma-blood contrast `(sPar - sRaw) < (sPar - sSup)` by exact gain `(sPar - sRaw) + (sRaw - sSup) = sPar - sSup`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hepatic Multifrequency MRE Blood-Signal Suppression Contrast Gain) (Python `0/0/0`, `bf89374df96960da`):** exact-Q/integer verification.
