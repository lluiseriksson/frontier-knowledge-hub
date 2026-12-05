# Sweep #7176 — Denoising Low-Latitude Ionograms Without Losing Spread-F Echoes: Constructive Lean 4 Universal Ionogram Echo Partition proving separating `tot` ionogram pixels into removed background noise `nBg` and preserved Spread-F ionospheric echoes `1 <= nSf` (`nBg + nSf = tot`) satisfies `nBg < tot` and `tot - nBg = nSf`. (`arXiv:2611.35451`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Mert Can Turkmen, Septi Perwitasari, Eng Leong Tan et al. ([arXiv:2611.35451](https://arxiv.org/abs/2611.35451))
- **Contribution:** `contributions/2026-12-04_ionog-spreadf-lean` (#6914)
- **Verification:** Python `0/0/0` (`664de7876c03ea3c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Ionogram Echo Partition proving separating `tot` ionogram pixels into removed background noise `nBg` and preserved Spread-F ionospheric echoes `1 <= nSf` (`nBg + nSf = tot`) satisfies `nBg < tot` and `tot - nBg = nSf`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Low-Latitude Ionogram Denoising Spread-F Echo Preservation Partition) (`0/0/0`):** exact arithmetic audit (`664de7876c03ea3c`).
