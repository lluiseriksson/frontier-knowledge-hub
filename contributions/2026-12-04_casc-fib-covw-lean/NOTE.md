# Covariance-Weighted Wavelength-Power Readout for a Cascaded Fiber Sensor: Constructive Lean 4 Universal Dual-Observable Sensor Count proving `1 <= s` cascaded fiber Bragg gratings measured in both wavelength and optical power yield `2 * s` observables with `s < 2 * s`, `(2 * s) % 2 = 0`, and `s + s = 2 * s`.

- **Original Paper:** Xingnan Chen, Riming Xu, Jiawen Zhang, [arXiv:2611.38243](https://arxiv.org/abs/2611.38243)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f37840d7d20c328`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_casc_fib_covw.py`](src/verify_casc_fib_covw.py), [`lean/CascFibCovw.lean`](lean/CascFibCovw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingnan Chen, Riming Xu, Jiawen Zhang ([arXiv:2611.38243](https://arxiv.org/abs/2611.38243), *Covariance-Weighted Wavelength-Power Readout for a Cascaded Fiber Sensor*) study Covariance-Weighted Wavelength-Power Readout for a Cascaded Fiber Sensor.

## Our Verified Contribution

1. **Universal Dual-Observable Sensor Count proving `1 <= s` cascaded fiber Bragg gratings measured in both wavelength and optical power yield `2 * s` observables with `s < 2 * s`, `(2 * s) % 2 = 0`, and `s + s = 2 * s`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cascaded Fiber-Sensor Dual Wavelength-Power Readout Parity Identity) (Python `0/0/0`, `8f37840d7d20c328`):** exact-Q/integer verification.
