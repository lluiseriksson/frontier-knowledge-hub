# Revisiting the holographic thermodynamics of charged Gauss--Bonnet AdS black holes: Constructive Lean 4 Universal Wald-Entropy Split proving total Gauss-Bonnet black-hole Wald entropy `sTot` decomposed into Bekenstein-Hawking area term `sBh` and positive Gauss-Bonnet curvature correction `1 <= sGb` (`sBh + sGb = sTot`) satisfies `sBh < sTot` and `sTot - sBh = sGb`.

- **Original Paper:** Limin Zeng, [arXiv:2611.41655](https://arxiv.org/abs/2611.41655)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`551e06013c6e1c57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gb_ads_htherm.py`](src/verify_gb_ads_htherm.py), [`lean/GbAdsHtherm.lean`](lean/GbAdsHtherm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Limin Zeng ([arXiv:2611.41655](https://arxiv.org/abs/2611.41655), *Revisiting the holographic thermodynamics of charged Gauss--Bonnet AdS black holes*) study Revisiting the holographic thermodynamics of charged Gauss--Bonnet AdS black holes.

## Our Verified Contribution

1. **Universal Wald-Entropy Split proving total Gauss-Bonnet black-hole Wald entropy `sTot` decomposed into Bekenstein-Hawking area term `sBh` and positive Gauss-Bonnet curvature correction `1 <= sGb` (`sBh + sGb = sTot`) satisfies `sBh < sTot` and `sTot - sBh = sGb`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Charged Gauss-Bonnet AdS Black-Hole Wald Entropy Area-vs-Higher-Curvature Split) (Python `0/0/0`, `551e06013c6e1c57`):** exact-Q/integer verification.
