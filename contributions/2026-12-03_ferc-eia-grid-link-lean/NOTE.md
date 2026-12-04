# A Harmonized Geospatial Dataset Linking U.S. Transmission Lines and the FERC Electric Utility Annual Report: Constructive Lean 4 Universal geospatial-financial record-linkage conservation proving matched lines `m <= T` plus unmatched lines `T - m` recover total grid assets `T`, with zero linkage gap IFF `m = T`

- **Original Paper:** Youba Nait Belaid, Rongxin Yin, Miguel Heleno, [arXiv:2612.02793](https://arxiv.org/abs/2612.02793)
- **Date (UTC):** 2026-12-04T02:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8953d534f6103c13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ferc_eia_grid_link.py`](src/verify_ferc_eia_grid_link.py), [`lean/FercEiaGridLink.lean`](lean/FercEiaGridLink.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youba Nait Belaid, Rongxin Yin, Miguel Heleno ([arXiv:2612.02793](https://arxiv.org/abs/2612.02793), *A Harmonized Geospatial Dataset Linking U.S. Transmission Lines and the FERC Electric Utility Annual Report*) study A Harmonized Geospatial Dataset Linking U.S. Transmission Lines and the FERC Electric Utility Annual Report.

## Our Verified Contribution

1. **Universal geospatial-financial record-linkage conservation proving matched lines `m <= T` plus unmatched lines `T - m` recover total grid assets `T`, with zero linkage gap IFF `m = T` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FERC-EIA Harmonized High-Voltage Transmission-Line Linkage Partition) (Python `0/0/0`, `8953d534f6103c13`):** exact-Q/integer verification.
