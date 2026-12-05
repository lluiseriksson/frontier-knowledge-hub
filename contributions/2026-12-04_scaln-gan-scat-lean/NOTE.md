# Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures: Constructive Lean 4 Universal Matthiessen Scattering Sum proving total 2DEG alloy scattering rate `rTot` partitioned into triangular Sc-rich nanodomain scattering `rDom` and uniform random-alloy background `1 <= rRnd` (`rDom + rRnd = rTot`) satisfies `rDom < rTot` and `rTot - rDom = rRnd`.

- **Original Paper:** Yuhao Yin, Shizhao Fan, [arXiv:2611.33868](https://arxiv.org/abs/2611.33868)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b5611bb9e87b877`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scaln_gan_scat.py`](src/verify_scaln_gan_scat.py), [`lean/ScalnGanScat.lean`](lean/ScalnGanScat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhao Yin, Shizhao Fan ([arXiv:2611.33868](https://arxiv.org/abs/2611.33868), *Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures*) study Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures.

## Our Verified Contribution

1. **Universal Matthiessen Scattering Sum proving total 2DEG alloy scattering rate `rTot` partitioned into triangular Sc-rich nanodomain scattering `rDom` and uniform random-alloy background `1 <= rRnd` (`rDom + rRnd = rTot`) satisfies `rDom < rTot` and `rTot - rDom = rRnd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ScAlN/GaN 2DEG Matthiessen Anomalous-Nanodomain vs Random-Alloy Scattering Split) (Python `0/0/0`, `2b5611bb9e87b877`):** exact-Q/integer verification.
