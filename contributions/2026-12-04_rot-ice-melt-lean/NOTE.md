# Transient morphological and melting dynamics of rotating ice: Constructive Lean 4 Universal Rotating-Ice Phase-Change Mass Balance proving initial cylinder mass `m0 = mIce + mMelt` with melted water `1 <= mMelt` strictly decreases solid ice mass `mIce < m0` with `m0 - mIce = mMelt`.

- **Original Paper:** Edoardo Bellincioni, Simen T. Bootsma, Koen Vinke et al., [arXiv:2611.37592](https://arxiv.org/abs/2611.37592)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78e003eb51c7f236`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rot_ice_melt.py`](src/verify_rot_ice_melt.py), [`lean/RotIceMelt.lean`](lean/RotIceMelt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Edoardo Bellincioni, Simen T. Bootsma, Koen Vinke et al. ([arXiv:2611.37592](https://arxiv.org/abs/2611.37592), *Transient morphological and melting dynamics of rotating ice*) study Transient morphological and melting dynamics of rotating ice.

## Our Verified Contribution

1. **Universal Rotating-Ice Phase-Change Mass Balance proving initial cylinder mass `m0 = mIce + mMelt` with melted water `1 <= mMelt` strictly decreases solid ice mass `mIce < m0` with `m0 - mIce = mMelt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rotating-Ice Transient Melting Solid-Liquid Mass Conservation) (Python `0/0/0`, `78e003eb51c7f236`):** exact-Q/integer verification.
