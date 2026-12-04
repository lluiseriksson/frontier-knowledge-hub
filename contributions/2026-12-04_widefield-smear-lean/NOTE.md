# Bandwidth Smearing and Time Decorrelation in Widefield Radio Astronomy: Constructive Lean 4 Universal Joint Smearing-Attenuation Bound proving positive bandwidth-smearing loss `dBw >= 1` and time-decorrelation loss `dTime >= 1` with `sObs + dBw + dTime = sTrue` enforce `sObs + 2 <= sTrue`

- **Original Paper:** Ruby Byrne, [arXiv:2612.04668](https://arxiv.org/abs/2612.04668)
- **Date (UTC):** 2026-12-04T12:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e29d151704b10f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_widefield_smear.py`](src/verify_widefield_smear.py), [`lean/WidefieldSmear.lean`](lean/WidefieldSmear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruby Byrne ([arXiv:2612.04668](https://arxiv.org/abs/2612.04668), *Bandwidth Smearing and Time Decorrelation in Widefield Radio Astronomy*) study Bandwidth Smearing and Time Decorrelation in Widefield Radio Astronomy.

## Our Verified Contribution

1. **Universal Joint Smearing-Attenuation Bound proving positive bandwidth-smearing loss `dBw >= 1` and time-decorrelation loss `dTime >= 1` with `sObs + dBw + dTime = sTrue` enforce `sObs + 2 <= sTrue` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Widefield Radio Astronomy Bandwidth-Time Smearing Attenuation Bound) (Python `0/0/0`, `1e29d151704b10f9`):** exact-Q/integer verification.
