# Denoising Low-Latitude Ionograms Without Losing Spread-F Echoes: Constructive Lean 4 Universal Ionogram Echo Partition proving separating `tot` ionogram pixels into removed background noise `nBg` and preserved Spread-F ionospheric echoes `1 <= nSf` (`nBg + nSf = tot`) satisfies `nBg < tot` and `tot - nBg = nSf`.

- **Original Paper:** Mert Can Turkmen, Septi Perwitasari, Eng Leong Tan et al., [arXiv:2611.35451](https://arxiv.org/abs/2611.35451)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`664de7876c03ea3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ionog_spreadf.py`](src/verify_ionog_spreadf.py), [`lean/IonogSpreadf.lean`](lean/IonogSpreadf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mert Can Turkmen, Septi Perwitasari, Eng Leong Tan et al. ([arXiv:2611.35451](https://arxiv.org/abs/2611.35451), *Denoising Low-Latitude Ionograms Without Losing Spread-F Echoes*) study Denoising Low-Latitude Ionograms Without Losing Spread-F Echoes.

## Our Verified Contribution

1. **Universal Ionogram Echo Partition proving separating `tot` ionogram pixels into removed background noise `nBg` and preserved Spread-F ionospheric echoes `1 <= nSf` (`nBg + nSf = tot`) satisfies `nBg < tot` and `tot - nBg = nSf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Latitude Ionogram Denoising Spread-F Echo Preservation Partition) (Python `0/0/0`, `664de7876c03ea3c`):** exact-Q/integer verification.
