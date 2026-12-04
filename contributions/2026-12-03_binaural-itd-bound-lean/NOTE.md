# BL3SS: Binaural Localization Beyond Geometric Limitations and Room Reverberation: Constructive Lean 4 Universal ITD enclosure theorem proving `|sin theta| <= 1` (`-r <= s <= r`, `0 <= d`) forces scaled interaural time difference inside `[-d*r, d*r]`

- **Original Paper:** Hongju Jeong, Jung-Woo Choi, [arXiv:2612.03887](https://arxiv.org/abs/2612.03887)
- **Date (UTC):** 2026-12-04T02:34:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df1ea015f3878d27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_binaural_itd_bound.py`](src/verify_binaural_itd_bound.py), [`lean/BinauralItdBound.lean`](lean/BinauralItdBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongju Jeong, Jung-Woo Choi ([arXiv:2612.03887](https://arxiv.org/abs/2612.03887), *BL3SS: Binaural Localization Beyond Geometric Limitations and Room Reverberation*) study BL3SS: Binaural Localization Beyond Geometric Limitations and Room Reverberation.

## Our Verified Contribution

1. **Universal ITD enclosure theorem proving `|sin theta| <= 1` (`-r <= s <= r`, `0 <= d`) forces scaled interaural time difference inside `[-d*r, d*r]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Binaural Localization Interaural Time Difference Physical Enclosure) (Python `0/0/0`, `df1ea015f3878d27`):** exact-Q/integer verification.
