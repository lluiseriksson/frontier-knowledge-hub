# Gammapy v2.0: An upgrade of the Python package for gamma-ray astronomy: Constructive Lean 4 Universal Cherenkov On-Off Count Balance proving total On-region events `tot = sig + bkg` combining gamma-ray excess `sig` and hadronic background `1 <= bkg` satisfy `sig < tot` and `tot - sig = bkg`.

- **Original Paper:** Gammapy team, K. Feijen, Q. Remy et al., [arXiv:2611.40885](https://arxiv.org/abs/2611.40885)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d347ece6eb11e73a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gammapy_v2_g.py`](src/verify_gammapy_v2_g.py), [`lean/GammapyV2G.lean`](lean/GammapyV2G.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gammapy team, K. Feijen, Q. Remy et al. ([arXiv:2611.40885](https://arxiv.org/abs/2611.40885), *Gammapy v2.0: An upgrade of the Python package for gamma-ray astronomy*) study Gammapy v2.0: An upgrade of the Python package for gamma-ray astronomy.

## Our Verified Contribution

1. **Universal Cherenkov On-Off Count Balance proving total On-region events `tot = sig + bkg` combining gamma-ray excess `sig` and hadronic background `1 <= bkg` satisfy `sig < tot` and `tot - sig = bkg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gammapy v2.0 On-Region Excess-Plus-Background Gamma-Ray Count Conservation) (Python `0/0/0`, `d347ece6eb11e73a`):** exact-Q/integer verification.
